"""Gemini generateContent with the Google Gen AI SDK."""
import os
import sys

from google import genai

MODEL = "gemini-3.8-flash"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = genai.Client(
    api_key=API_KEY,
    http_options=genai.types.HttpOptions(
        base_url="https://apirouter.pleum.ai", api_version="v1beta"
    ),
)

response = client.models.generate_content(model=MODEL, contents="Hello")
print(response.text)
