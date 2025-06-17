import base64
from io import BytesIO
from PIL.ImageFile import ImageFile
from PIL import Image
import os


def image_to_base64(img_input: ImageFile | str | os.PathLike) -> str:
    """
    Converte un'immagine in una stringa base64.

    Parametri
    ----------
    img_input
        Può essere:
        • un percorso (str o os.PathLike) verso un file immagine;
        • un oggetto `PIL.Image.Image` già caricato.

    Ritorna
    -------
    str
        La rappresentazione base64 (codificata in UTF‑8) dell'immagine.
    """
    # Import locale per evitare una dipendenza inutile se il modulo
    # viene usato solo per costanti o altro.

    # Gestione input
    if isinstance(img_input, (str, os.PathLike)):
        img = Image.open(img_input)
    elif isinstance(img_input, (Image.Image, ImageFile)):
        img = img_input
    else:
        raise TypeError(
            "img_input deve essere un percorso a file immagine oppure un oggetto PIL.Image.Image"
        )

    # Serializza l'immagine in memoria
    buffer = BytesIO()
    img_format = img.format if img.format else "PNG"
    img.save(buffer, format=img_format)

    # Codifica in base64 e ritorna stringa UTF‑8
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

