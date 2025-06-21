import os

def extract_file_extension(filename):
    """
    Estrae l'estensione del file dal nome del file.
    Restituisce l'estensione inclusa di punto (es: '.txt'), oppure una stringa vuota se non c'è estensione.
    """
    _, ext = os.path.splitext(filename)
    return ext