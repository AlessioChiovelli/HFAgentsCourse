import base64

def bytes_to_base64(data: bytes) -> str:
    """
    Converte un oggetto bytes in una stringa codificata in base64.

    Args:
        data (bytes): I dati da convertire.

    Returns:
        str: La rappresentazione base64 dei dati.
    """
    return base64.b64encode(data).decode('utf-8')