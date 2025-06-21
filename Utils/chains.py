from langchain_core.runnables import Runnable
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import BaseTransformOutputParser, StrOutputParser
from langchain.chat_models import init_chat_model
from typing import Literal
from pydantic import BaseModel
from typing import List, Literal, Union, Any
import re

from Utils import image_to_base64, extract_file_extension

IMAGE_MIME_TYPES = Literal['image/png', 'image/jpeg', 'image/gif', 'image/webp']
AUDIO_MIME_TYPES = Literal[ "audio/mp3", "audio/wav", "audio/flac","audio/aac", "audio/ogg"]

class TextContent(BaseModel):
    type: Literal["text"] = "text"
    text: str

class FileContent(BaseModel):
    type: Literal["file"]
    source_type: Literal["base64"]
    data: str
    mime_type: str

class Base64ImageContent(BaseModel):
    type: Literal["image"] = "image"
    source_type: Literal["base64"] = "base64"
    mime_type: IMAGE_MIME_TYPES = "image/png"
    data: str

class Base64AudioContent(BaseModel):
    type: Literal["audio"] = "audio"
    source_type: Literal["base64"] = "base64"
    mime_type: AUDIO_MIME_TYPES = "audio/mp3"
    data: str

class UrlImageContent(BaseModel):
    type: Literal["image"] = "image"
    source_type: Literal["url"] = "url"
    url: str

Content = Union[TextContent, TextContent, FileContent, Base64ImageContent, Base64AudioContent, UrlImageContent]
ROLES_PROMPTS = Literal['user', 'system', 'assistant']

class Message(BaseModel):
    role: ROLES_PROMPTS
    content: List[Content]

def get_chain(
        model_settings : dict, 
        # messages : List[Message], 
        output_parser : BaseTransformOutputParser = StrOutputParser()
    ) -> Runnable:
    chat_model = init_chat_model(**model_settings)
    chain : Runnable = chat_model | output_parser
    return chain

def execute_chain(
        chain : Runnable,
        messages : List[Message]
    ) -> Any:

    return chain.invoke([msg.model_dump() for msg in messages])