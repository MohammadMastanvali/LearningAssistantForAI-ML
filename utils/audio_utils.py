from gtts import gTTS
import os
from datetime import datetime

def text_to_audio(text):
    os.makedirs("generated_audio", exist_ok=True)

    filename = f"audio_{datetime.now().strftime('%Y%m%d%H%M%S')}.mp3"
    path = os.path.join("generated_audio", filename)

    tts = gTTS(text=text)
    tts.save(path)

    return filename
