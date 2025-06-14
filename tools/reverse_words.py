from langchain_core.tools import tool

@tool
def reverse_words(text: str) -> str:
    """Reverse the input text.
    This function takes a string input and returns the reversed version of it.
    It raises a ValueError if the input string is empty.
    This tool might be useful in enigmas where the input query seems illogical and unreadable.
    """
    if not text:raise ValueError("Il testo non può essere vuoto.")
    return text[::-1]