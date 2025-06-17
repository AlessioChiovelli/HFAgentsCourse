from langchain_core.tools import tool, Tool
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from PIL import Image
from PIL.ImageFile import ImageFile
from typing import Optional, Literal
from functools import partial
import os

from Utils import *

def extract_image_mime_type(img:ImageFile) -> IMAGE_MIME_TYPES:
    img_mime_type : str | None = img.format
    assert img_mime_type is not None, "The image format could not be determined. Please provide a valid image file."
    img_mime_type = f'image/{img_mime_type.lower()}' if hasattr(img, 'format') else 'image/webp'
    assert img_mime_type in ['image/jpeg', 'image/jpg', 'image/png', 'image/webp'], "Unsupported image format. Supported formats are: jpeg, jpg, png, webp."
    return img_mime_type # type: ignore

def image_base_tool_template(image : str | ImageFile, system_prompt : str, additional_user_query : Optional[str] = "") -> str:
    prompt_messages =  [Message(role = 'system', content=[TextContent(text = system_prompt)]), ]

    if isinstance(image, str):
        if os.path.exists(image): # the image was passed as a path
            image = Image.open(image)
            img = Image.open(image) if isinstance(image, str) else image
        else: #  we passed a base64 string
            img = base64_to_pil_image(image)
    elif isinstance(image, ImageFile):
        img = image
    user_message_content = []
    user_message_content.append(
        Base64ImageContent(
        data=image_to_base64(image), 
        mime_type=extract_image_mime_type(img) # TODO: fix the linter error
    ))
    if additional_user_query:
        user_message_content.append(TextContent(text=additional_user_query))
    user_message = Message(role = 'user', content = user_message_content) 
    prompt_messages.append(user_message)
    image_descriptor_llm_chain = get_chain(model_settings ={"model" : "gpt-4.1", "temperature": 0.5})
    try:
        llm_image_description : str = execute_chain(chain = image_descriptor_llm_chain, messages=prompt_messages)
    except Exception as e:
        llm_image_description = f"I could not retrieve a description for the image due to the following error: {str(e)}"
    return llm_image_description

DESCRIBE_IMAGE_SYSTEM_PROMPT = ''.join([
        'You need to provide a description of what is inside the image',
        'Additionally, the user may give you some additional info in a query',
        'If so, use it to give a more precise answer'
    ])
EXTRACT_TEXT_FROM_IMAGE_SYSTEM_PROMPT = ''.join([
        'You need to extract the text from the image',
        'Additionally, the user may give you some additional info in a query',
        'If so, use it to give a more precise answer'
    ])
describe_image_tool = Tool(
    name = "DescribeImageTool", 
    description="""
This tool describes the content of an image. 
The image can be passed as a base64 string, a PIL image or as a path to an image file.
The images, if passed as paths, are in your mount disk.
Additionally, this tool can take a user query that can be used to provide a more precise answer.
""", 
    func = partial(image_base_tool_template, system_prompt = DESCRIBE_IMAGE_SYSTEM_PROMPT)
)
extract_text_from_image = Tool(
    name = "ExtractImageTextTool", 
    description="""
This tool extracts the text contained inside of an image. 
The image can be passed as a base64 string, a PIL image or as a path to an image file.
The images, if passed as paths, are in your mount disk.
Additionally, this tool can take a user query that can be used to provide a more precise answer.
""", 
    func = partial(image_base_tool_template, system_prompt = EXTRACT_TEXT_FROM_IMAGE_SYSTEM_PROMPT)
)