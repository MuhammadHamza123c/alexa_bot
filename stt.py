from faster_whisper import WhisperModel
import os
import uuid

# Load model once globally (IMPORTANT for speed)
model = WhisperModel("base", compute_type="int8")

def convert_stt(file) -> str:
    """
    Convert uploaded audio file to text
    :param file: FastAPI UploadFile object
    :return: transcribed text
    """

    # Create unique temp file name
    temp_filename = f"temp_{uuid.uuid4().hex}.mp3"

    # Save file
    with open(temp_filename, "wb") as buffer:
        buffer.write(file.file.read())

  
        # Transcribe
    segments, _ = model.transcribe(temp_filename)

        # Combine text
    text = " ".join([seg.text for seg in segments])
    print(text)

    
    return text