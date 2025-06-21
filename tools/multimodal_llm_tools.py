from langchain_core.tools import Tool
from PIL import Image
from PIL.ImageFile import ImageFile
from typing import Optional
from functools import partial
import os

from Utils import *
from langchain_core.tools import tool

def parse_multimodal_contents(**kwargs) -> list[Content]:
    """
    Parses the contents of the multimodal message.
    """
    contents = []
    if  (image := kwargs.get('image')):
        if isinstance(image, str):
            if os.path.exists(image):  # the image was passed as a path
                img = Image.open(image) if isinstance(image, str) else image
            else: #  we passed a base64 string
                img = base64_to_pil_image(image)
        elif isinstance(image, ImageFile):
            img = image
        contents.append(Base64ImageContent(data=image_to_base64(image), mime_type=extract_image_mime_type(img)))
    if (audio_path :=kwargs.get('audio')):
        audio_base64 = bytes_to_base64(open_file_bytes(audio_path))
        contents.append(Base64AudioContent(data=audio_base64, mime_type=get_audio_mime_type_from_audio_file_path(audio_path)))
    return contents

def multimodal_tool_template(
        system_prompt : str, 
        image: ImageFile | str | None,
        audio: str | None,
        model_settings : dict = {"model": "gpt-4.1", "temperature": 0.5},
        additional_user_query : Optional[str] = "", 
    ) -> str:
    prompt_messages =  [Message(role = 'system', content=[TextContent(text = system_prompt)]), ]
    user_message_content = []
    user_message_content += parse_multimodal_contents(image = image, audio = audio)
    if additional_user_query:user_message_content.append(TextContent(text=additional_user_query))
    user_message = Message(role = 'user', content = user_message_content) 
    prompt_messages.append(user_message)
    image_descriptor_llm_chain = get_chain(model_settings = model_settings)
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
SUMMARIZE_AUDIO_SYSTEM_PROMPT = ''.join([
        'Summarize what has been said in this audio file',
    ])

# describe_image_tool = Tool(
#     name = "DescribeImageTool", 
#     description="""
# This tool describes the content of an image. 
# The image can be passed as a base64 string, a PIL image or as a path to an image file.
# The images, if passed as paths, are in your mount disk.
# Additionally, this tool can take a user query that can be used to provide a more precise answer.

# Args:
#     image (str | PIL.ImageFile): The image to be described. This parameter is required.
#     additional_user_query (str, optional): Additional information or query from the user to refine the description.
# Returns:
#     str: The description of the image.
# Note:
#     The 'image' parameter must be provided, otherwise the tool will not work as expected.
# """, 
#     func = lambda *args, **kwargs: image_base_tool_template(
#         system_prompt=DESCRIBE_IMAGE_SYSTEM_PROMPT,
#         audio=None,
#         **kwargs)
#     # partial(image_base_tool_template, system_prompt = DESCRIBE_IMAGE_SYSTEM_PROMPT, audio = None)
# )
# extract_text_from_image = Tool(
#     name = "ExtractImageTextTool", 
#     description="""
# This tool extracts the text contained inside of an image. 
# The image can be passed as a base64 string, a PIL image or as a path to an image file.
# The images, if passed as paths, are in your mount disk.
# Additionally, this tool can take a user query that can be used to provide a more precise answer.

# Args:
#     image (str | PIL.ImageFile): The image to be described. This parameter is required.
#     additional_user_query (str, optional): Additional information or query from the user to refine the description.
# Returns:
#     str: The description of the image.
# Note:
#     The 'image' parameter must be provided, otherwise the tool will not work as expected.
# """, 
#     func = lambda *args, **kwargs: image_base_tool_template(
#         system_prompt=EXTRACT_TEXT_FROM_IMAGE_SYSTEM_PROMPT,
#         audio=None,
#         **kwargs)
#     # partial(image_base_tool_template, system_prompt = EXTRACT_TEXT_FROM_IMAGE_SYSTEM_PROMPT, audio = None)
# )
# summarize_audio_content = Tool(
#     name = "AnalizeAudioContentTool", 
#     description="""
# This tool analizes and summarizes the content of an audio file.

# Args:
#     audio (str): The path where to extract the audio from.    
#     additional_user_query (str, optional): Additional information or query from the user to refine the description.
# Returns:
#     str: The audio summarized.
# Note:
#     The 'audio' parameter must be provided, otherwise the tool will not work as expected.
# """, 
#     func = lambda *args, **kwargs: image_base_tool_template(
#     system_prompt=SUMMARIZE_AUDIO_SYSTEM_PROMPT,
#     image=None,
#     **kwargs)
#     # partial(image_base_tool_template, system_prompt = SUMMARIZE_AUDIO_SYSTEM_PROMPT, image = None)
# )


@tool("DescribeImageTool", parse_docstring=True)
def describe_image_tool(image: ImageFile | str, additional_user_query: Optional[str] = "") -> str:
    """Describes the content of an image. The image can be a base64 string, a PIL image, or a path to an image file.
    Optionally, a user query can be provided to refine the description.

    Args:
        image (ImageFile | str): path to the image or base64 string of the image or Opened ImageFile.
        additional_user_query (Optional[str], optional): An additional user string query. Defaults to "".

    Returns:
        str: The description of the image.
    """
    return multimodal_tool_template(
        system_prompt=DESCRIBE_IMAGE_SYSTEM_PROMPT,
        model_settings={"model": "gpt-4.1", "temperature": 0.5}, 
        image=image,
        audio=None,
        additional_user_query=additional_user_query
    )

@tool("ExtractImageTextTool", parse_docstring=True)
def extract_text_from_image_tool(image: ImageFile | str, additional_user_query: Optional[str] = "") -> str:
    """Extracts the text contained inside an image. The image can be a base64 string, a PIL image, or a path to an image file.
    Optionally, a user query can be provided to refine the extraction.

    Args:
        image (ImageFile | str): path to the image or base64 string of the image or Opened ImageFile.
        additional_user_query (Optional[str], optional): An additional user string query. Defaults to "".

    Returns:
        str: The extracted text from the image.
    """
    return multimodal_tool_template(
        system_prompt=EXTRACT_TEXT_FROM_IMAGE_SYSTEM_PROMPT,
        model_settings={"model": "gpt-4o-mini-audio", "temperature": 0.5, "modalities" : ["text"]}, 
        image=image,
        audio=None,
        additional_user_query=additional_user_query
    )

@tool("AnalizeAudioContentTool", parse_docstring=True)
def summarize_audio_content_tool(audio: str, additional_user_query: Optional[str] = "") -> str:
    """Analyzes and summarizes the content of an audio file. The audio must be provided as a file path.
    Optionally, a user query can be provided to refine the summary.

    Args:
        audio (str): The path to the audio file to be summarized.
        additional_user_query (Optional[str], optional): An additional user string query. Defaults to "".

    Returns:
        str: The summarized content of the audio file.
    """
    return multimodal_tool_template(
        system_prompt=SUMMARIZE_AUDIO_SYSTEM_PROMPT,
        model_settings={"model": "gpt-4o-audio-preview", "temperature": 0.5}, 
        image=None,
        audio=audio,
        additional_user_query=additional_user_query
    )