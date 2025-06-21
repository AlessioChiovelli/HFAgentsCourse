import base64
from io import BytesIO
from PIL.ImageFile import ImageFile
from PIL import Image

from Utils.chains import IMAGE_MIME_TYPES

def extract_image_mime_type(img:ImageFile) -> IMAGE_MIME_TYPES:
    img_mime_type : str | None = img.format
    assert img_mime_type is not None, "The image format could not be determined. Please provide a valid image file."
    img_mime_type = f'image/{img_mime_type.lower()}' if hasattr(img, 'format') else 'image/webp'
    assert img_mime_type in ['image/jpeg', 'image/jpg', 'image/png', 'image/webp'], "Unsupported image format. Supported formats are: jpeg, jpg, png, webp."
    return img_mime_type # type: ignore