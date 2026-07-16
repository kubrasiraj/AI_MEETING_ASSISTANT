import whisper
import os
import tempfile
from pydub import AudioSegment


def load_whisper_model():
    """
    Load Whisper speech recognition model.
    """

    model = whisper.load_model("base")

    return model



def convert_to_wav(audio_path):
    """
    Convert audio files like mp3, m4a into wav format.
    """

    file_extension = os.path.splitext(audio_path)[1].lower()


    if file_extension == ".wav":
        return audio_path


    audio = AudioSegment.from_file(audio_path)


    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".wav"
    )


    wav_path = temp_file.name


    audio.export(
        wav_path,
        format="wav"
    )


    return wav_path



def transcribe_audio(audio_path):


    print("Checking file...")
    """
    Convert audio into text using Whisper.
    """

    try:

        if not os.path.exists(audio_path):
            raise FileNotFoundError(
                "Audio file not found"
            )


        print("Converting audio...")


        wav_path = convert_to_wav(audio_path)


        print("Loading Whisper model...")


        model = load_whisper_model()


        print("Transcribing audio...")


        result = model.transcribe(
            wav_path
        )


        transcript = result["text"]


        print("Transcription completed!")


        return transcript



    except Exception as e:

        return f"Error: {str(e)}"