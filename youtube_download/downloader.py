import os
import yt_dlp
import re


def download_audio(video_url, output_dir="downloads"):
    """
    Download audio from a YouTube video and return
    the path of the downloaded MP3 file.
    """

    os.makedirs(output_dir, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "quiet": True,
        "noplaylist": True,
    }

    try:

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(video_url, download=True)
            title = re.sub(r'[\\/*?:"<>|]', "", info["title"])

            audio_path = os.path.join(
                output_dir,
                f"{title}.mp3"

           
            )

            return audio_path

    except Exception as e:

        raise Exception(
            f"Error downloading audio: {e}"
        )