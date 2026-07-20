# youtube_download/downloader.py - Fixed version
import os
import yt_dlp
import re

def download_audio(video_url, output_dir="downloads"):
    """
    Download audio from a YouTube video and return
    the path of the downloaded MP3 file.
    """

    os.makedirs(output_dir, exist_ok=True)

    # Get the current working directory
    current_dir = os.getcwd()
    full_output_dir = os.path.join(current_dir, output_dir)
    os.makedirs(full_output_dir, exist_ok=True)

    ydl_opts = {
        "cookiesfrombrowser": ("chrome",),
        "format": "bestaudio/best",
        "outtmpl": os.path.join(full_output_dir, "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "quiet": False,  # Set to False for debugging
        "noplaylist": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            title = re.sub(r'[\\/*?:"<>|]', "", info["title"])
            
            # The file might have .mp3 extension after post-processing
            audio_path = os.path.join(full_output_dir, f"{title}.mp3")
            
            # Check if file exists, if not try with different extensions
            if not os.path.exists(audio_path):
                # Try with .webm or other extensions
                for ext in ['.mp3', '.m4a', '.webm']:
                    test_path = os.path.join(full_output_dir, f"{title}{ext}")
                    if os.path.exists(test_path):
                        audio_path = test_path
                        break
            
            print(f"Downloaded audio path: {audio_path}")
            print(f"File exists: {os.path.exists(audio_path)}")
            
            return audio_path

    except Exception as e:
        raise Exception(f"Error downloading audio: {e}")