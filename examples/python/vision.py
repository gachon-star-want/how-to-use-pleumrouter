"""Image input. Usage: python vision.py [IMAGE_URL_OR_FILE]"""
import base64
import mimetypes
import os
import struct
import sys
import zlib

from openai import OpenAI

# The model must list "image" in its input modalities.
MODEL = "gpt-6.1-sol"
API_KEY = os.environ.get("PLEUM_API_KEY") or sys.exit(
    "Set PLEUM_API_KEY first: export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx"
)

client = OpenAI(api_key=API_KEY, base_url="https://apirouter.pleum.ai/v1")


def red_square_png(size: int = 64) -> bytes:
    """Built-in test image, so the script runs without a file."""
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    rows = (b"\x00" + b"\xff\x00\x00" * size) * size
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")


def to_url(source: str | None) -> str:
    if source and source.startswith(("http://", "https://")):
        return source
    if source:
        with open(source, "rb") as f:
            data = f.read()
        mime = mimetypes.guess_type(source)[0] or "image/png"
    else:
        data, mime = red_square_png(), "image/png"
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"


response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What is in this image?"},
                {"type": "image_url", "image_url": {"url": to_url(sys.argv[1] if len(sys.argv) > 1 else None)}},
            ],
        }
    ],
)
print(response.choices[0].message.content)
