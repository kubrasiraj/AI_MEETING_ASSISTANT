# youtube_download/downloader.py - Fixed version
import os
import yt_dlp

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
        "cookiefile": "cookies.txt",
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

            # Ask yt-dlp itself for the actual final file path instead of
            # guessing it — yt-dlp's own filename sanitization (especially
            # on Windows) does not match a hand-rolled regex, so
            # reconstructing the name manually can point to a file that
            # was never created.
            audio_path = None
            requested_downloads = info.get("requested_downloads")
            if requested_downloads:
                audio_path = requested_downloads[0].get("filepath")

            if not audio_path or not os.path.exists(audio_path):
                # Fallback: derive it from yt-dlp's own prepared filename,
                # swapping the extension for the postprocessor's output
                # format (mp3).
                base_path = ydl.prepare_filename(info)
                base, _ = os.path.splitext(base_path)
                audio_path = f"{base}.mp3"

            if not os.path.exists(audio_path):
                raise FileNotFoundError(
                    f"Downloaded audio file not found at expected path: {audio_path}"
                )

            print(f"Downloaded audio path: {audio_path}")
            print(f"File exists: {os.path.exists(audio_path)}")

            return audio_path

    except Exception as e:
        raise Exception(f"Error downloading audio: {e}")