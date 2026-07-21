


import whisper
import os
import tempfile
from pydub import AudioSegment

_model_cache = None  # cached model, loaded only once

def load_whisper_model():
    global _model_cache
    if _model_cache is None:
        _model_cache = whisper.load_model("base")
    return _model_cache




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


    

    try:

        if not os.path.exists(audio_path):
            raise FileNotFoundError(
                "Audio file not found"
            )


      


        wav_path = convert_to_wav(audio_path)




        model = load_whisper_model()


       


        result = model.transcribe(
            wav_path
        )


        transcript = result["text"]


        


        return transcript



    except Exception as e:

        return f"Error: {str(e)}"