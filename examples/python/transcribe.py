"""Speech to text. Usage: python transcribe.py [AUDIO_FILE] (default: speech.wav)"""
import os
import sys

from openai import OpenAI

MODEL = "whisper-1"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


path = sys.argv[1] if len(sys.argv) > 1 else "speech.wav"
if not os.path.isfile(path):
    sys.exit(f"Audio file not found: {path}. Run speech.py first or pass a file path.")

with open(path, "rb") as f:
    response = client.audio.transcriptions.create(model=MODEL, file=f)
print(response.text)
