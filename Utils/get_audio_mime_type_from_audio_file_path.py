from Utils.chains import AUDIO_MIME_TYPES
from Utils.extract_file_extension import extract_file_extension

AUDIO_MIME_TYPE_MAPPING = {
    "mp3" : "audio/mp3", 
    "wav" : "audio/wav", 
    "flac" : "audio/flac",
    "aac" : "audio/aac", 
    "ogg" : "audio/ogg"
}

def get_audio_mime_type_from_audio_file_path(audio_file_path: str) -> AUDIO_MIME_TYPES:
    """
    Returns the MIME type for the given audio file extension.
    """
    extension = extract_file_extension(audio_file_path).replace('.', '').lower()
    return AUDIO_MIME_TYPE_MAPPING[extension]