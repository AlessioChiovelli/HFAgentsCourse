import base64
from io import BytesIO
from PIL.ImageFile import ImageFile
from PIL import Image

def base64_to_pil_image(base64_str: str) -> ImageFile:
    """
    Converte una stringa base64 in un oggetto PIL ImageFile.

    Args:
        base64_str (str): La stringa base64 da convertire.

    Returns:
        ImageFile: L'immagine PIL risultante.
    """
    img_bytes = base64.b64decode(base64_str)
    buffered = BytesIO(img_bytes)
    return Image.open(buffered)
