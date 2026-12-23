"""Text to speech. Writes speech.wav."""
import os
import sys

from openai import OpenAI

MODEL = "gemini-3.8-flash-tts"
VOICE = "Kore"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


response = client.audio.speech.create(
    model=MODEL,
    input="Hello from PleumRouter.",
    voice=VOICE,
    response_format="wav",
)
response.write_to_file("speech.wav")
print("saved speech.wav")
