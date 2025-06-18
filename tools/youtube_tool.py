from langchain.tools import tool
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled
import re

@tool("YoutubeTranscriptionTool", parse_docstring=True)
def custom_youtube_transcription_tool(video_url : str) -> str:
    """Gets the transcription of a YouTube video (only if the subtitles are active in the searched video).

    Args:
        video_url (str): The URL of the YouTube video for which you want to get the transcription.

    Returns:
        str: the transcription of the YouTube video, or an error message if the transcription cannot be retrieved.
    """
    # Extract ID of video from URL
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11})(&)(.*)", video_url)
    if not match:
        return "Invalid URL or if not found"
    video_id = match.group(1)
    ytt_api = YouTubeTranscriptApi()
    try:
        fetched_video = ytt_api.fetch(video_id)
    except TranscriptsDisabled as disabled_subtitles_error:
        return "I could not retrieve the video transcription. Most probably, the requested video does not have the subtitles enabled."
    except Exception as unknown_error:
        return "I could not retrieve the video transcription due to an unknown error."
    video_transcription : str = "".join([snippet.text for snippet in fetched_video.snippets])
    return video_transcription

# print("Apple WWDC")
# print(custom_youtube_transcription_tool("https://www.youtube.com/watch?v=0_DjDdfqtUE&t=3s"))
# print(3*"\n")
# print(300*"*")
# print(3*"\n")
# print("Ginevra's transcription tool")
# print(custom_youtube_transcription_tool("https://www.youtube.com/watch?v=M3drZ3JLmfE&list=RDM3drZ3JLmfE&start_radio=1")[:100])