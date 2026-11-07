import asyncio
import edge_tts
import pygame
from io import BytesIO

VOICE = "en-US-AriaNeural"

def speaking(text : str):
    pygame.mixer.init()

    async def generate_speech(text):
        communicate = edge_tts.Communicate(
            text=text,
            voice=VOICE,
            rate="+0%",
            volume="+0%",
            pitch="+0Hz"
        )

        audio_data = BytesIO()

        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_data.write(chunk["data"])

        audio_data.seek(0)
        return audio_data

    def speak(text):
        audio_data = asyncio.run(generate_speech(text))

        pygame.mixer.music.load(audio_data, "mp3")
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

    
    speak(text)