import numpy as np
import cv2
import easyocr
import requests
from typing import Optional

class ImageReader:
    def __init__(self, language: str = "pt") -> None:
        self.__language = language
        self.__reader = easyocr.Reader([self.__language])

    def read(self, url: str, apply_preprocessing: bool = True) -> Optional[str]:
        image = self.__load(url)
        if image is None:
            return None

        if apply_preprocessing:
            image = self.__preprocess(image)

        try:
            result = self.__reader.readtext(image)
            text = " ".join([x[1] for x in result])
            return text.strip()
        except Exception:
            return None

    @classmethod
    def __load(cls, url: str) -> Optional[np.ndarray]:
        try:
            response = requests.get(url, stream=True, timeout=10)
            response.raise_for_status()
            image_array = np.asarray(bytearray(response.content), dtype=np.uint8)
            image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
            return image
        except Exception:
            return None

    @classmethod
    def __preprocess(cls, image: np.ndarray) -> np.ndarray:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)
        return thresh
