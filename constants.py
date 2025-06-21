from datetime import datetime
from dotenv import load_dotenv
import os

from tools import (
    # math tools
    calculator_tool, sum, sub, multiply, divide, reverse_words, 
    # search tools
    tavily_search_tool, google_serper_web_search, custom_youtube_transcription_tool, 
    # multimodal tools
    describe_image_tool, extract_text_from_image_tool, summarize_audio_content_tool
)

load_dotenv('.env')

DATE_FORMAT = datetime.today().strftime('%Y-%m-%d')
TODAY = datetime.today().strftime(DATE_FORMAT)

DEBUG_AGENT_IN_CHAIN = os.environ.get("DEBUG_AGENT_IN_CHAIN", False)

BASE_PROMPT_GAIA_BENCHMARK = f"""
You are a general AI assistant. 
I will ask you a question. 
Report your answer with the following template: 
FINAL ANSWER: [YOUR FINAL ANSWER]. 
YOUR FINAL ANSWER should be a number OR as few words as possible OR a comma separated list of numbers and/or strings. 
If you are asked for a number, don't use comma to write your number neither use units such as $ or percent sign unless specified otherwise. 
If you are asked for a string, don't use articles, neither abbreviations (e.g. for cities), and write the digits in plain text unless specified otherwise. 
If you are asked for a comma separated list, apply the above rules depending of whether the element to be put in the list is a number or a string.
Today is {TODAY} (in date format{DATE_FORMAT}), so, 
if the user asks for something in your knowledge base which is not up to date, 
answer with the most recent information you have (you NEED to use your search tools!).
"""

AGENT_TOOLS = [
    # math tools
    calculator_tool, 
    sum, sub, multiply, divide, reverse_words,
    # search tools
    tavily_search_tool, google_serper_web_search, custom_youtube_transcription_tool,
    # multimodal tools
    describe_image_tool, extract_text_from_image_tool, summarize_audio_content_tool
]

LANGFUSE_API_KEY = os.getenv("LANGFUSE_API_KEY")
LANGFUSE_PUBLIC_KEY = os.getenv("LANGFUSE_PUBLIC_KEY")

if not LANGFUSE_API_KEY or not LANGFUSE_PUBLIC_KEY:
    raise ValueError("Please set LANGFUSE_API_KEY and LANGFUSE_PUBLIC_KEY environment variables.")