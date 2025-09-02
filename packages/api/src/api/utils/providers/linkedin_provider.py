from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from api.config import Config
from api.utils.providers.base_provider import BaseProvider

class LinkedInProvider(BaseProvider):
    DEFAULT_WAIT_TIME: int = 20

    def __init__(self) -> None:
        self.__driver = webdriver.Remote(command_executor=Config.SELENIUM_WEBDRIVER_HOST, options=Options())
        self.__wait = WebDriverWait(self.__driver, self.DEFAULT_WAIT_TIME)

    def create_reply(self, full_urn: str, content: str) -> None:
        self.__login()
        self.__driver.get(f"https://linkedin.com/feed/update/{full_urn}")
        form = self.__wait.until(EC.presence_of_element_located((By.XPATH, "//form[contains(@class,'comments-comment-box__form')]")))
        comment_box = form.find_element(By.XPATH, ".//div[@contenteditable='true']")
        comment_box.send_keys(self.__sanitize_content(content))

        submit_button = self.__wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'comments-comment-box__submit-button--cr')]")))
        self.__driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
        submit_button.click()

    def __login(self) -> None:
        self.__driver.get("https://www.linkedin.com/login")
        email = self.__wait.until(EC.element_to_be_clickable((By.XPATH, "//input[contains(@id,'username')]")))
        email.send_keys(Config.API_LINKEDIN_EMAIL)

        password = self.__wait.until(EC.element_to_be_clickable((By.XPATH, "//input[contains(@id,'password')]")))
        password.send_keys(Config.API_LINKEDIN_PASSWORD)
        password.submit()

    @classmethod
    def __sanitize_content(cls, content) -> str:
        return "".join(x for x in content if ord(x) <= 0xFFFF)
