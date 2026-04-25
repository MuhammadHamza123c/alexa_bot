from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from ai import ask_ai
from stt import convert_stt
import edge_tts
import uuid
import os

app = FastAPI()

VOICE = "en-IN-PrabhatNeural"


# ------------------ TTS FUNCTION ------------------
async def tts(text: str, filename: str):
    result_text = ask_ai(text=text)

    tts_engine = edge_tts.Communicate(
        result_text,
        VOICE,
        volume="+100%"
    )

    await tts_engine.save(filename)


# ------------------ TTS API ------------------
@app.get("/tts")
async def speak(text: str = "Hello ESP32"):
    if text=='ehd e wafa':
        return FileResponse('ehd.mp3',media_type='audio/mpeg')
    elif text=='dastak':
        return FileResponse('dastak.mp3',media_type='audio/mpeg')
    elif text=='piya ghar aya':
        return FileResponse('piya_ghar.mp3',media_type='audio/mpeg')
    elif text=='rabba lakh lakh':
        return FileResponse('rabba_lakh_lakh.mp3',media_type='audio/mpeg')
    filename ="output.mp3"

    await tts(text, filename)

    return FileResponse(filename, media_type="audio/mpeg")


# ------------------ STT API ------------------
@app.post("/stt")
async def speech_to_text(file: UploadFile = File(...)):
    text = convert_stt(file)
    return {"text": text}


# ------------------ STT + AI + TTS (FULL PIPELINE) ------------------
@app.post("/voice-ai")
async def voice_ai(file: UploadFile = File(...)):
    # Step 1: Speech to Text
    user_text = convert_stt(file)

    # Step 2: AI + TTS
    filename = "output.mp3"
    await tts(user_text, filename)
    print('Step 2 complete text to speech')

    return FileResponse(filename, media_type="audio/mpeg")