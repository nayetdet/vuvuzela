from typing import Optional
from api.utils.readers.image_reader import ImageReader

class ReaderInstance:
    __image_reader: Optional[ImageReader] = None

    @classmethod
    def get_image_reader(cls) -> ImageReader:
        if cls.__image_reader is None:
            cls.__image_reader = ImageReader()
        return cls.__image_reader
