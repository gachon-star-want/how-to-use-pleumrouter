# Speech, transcription and realtime voice

PleumRouter has text-to-speech (TTS) at `POST /v1/audio/speech`, speech-to-text (STT) at `POST /v1/audio/transcriptions`, and a realtime WebSocket at `WS /v1/realtime`. TTS and STT are compatible with the OpenAI Audio API.

> Official docs: https://router.pleum.ai/docs/api/audio · https://router.pleum.ai/docs/api/realtime

## How do I turn text into speech?

Send `model` and `input`. If you omit `voice`, the model's default voice is used.

```bash
curl --fail-with-body https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": "Hello from PleumRouter.",
    "voice": "Kore",
    "response_format": "wav"
  }' \
  --output out.wav
```

The response body is raw audio bytes, not JSON. Cost is in the `X-Cost-Krw` and `X-Cost-Usd` response headers.

- Supported `response_format` values (`wav`, `mp3` and so on) differ by model. Check `Content-Type` for the actual format.
- `speed` is 0.25-4.0. Models without speed support ignore it and list it in the `X-Pleum-Ignored-Params` header.
- `input` is limited to 100,000 characters per request, and model caps apply first. For example `eleven_v3` allows 5,000 and `eleven_multilingual_v2` 10,000.
- For ElevenLabs, Fish Audio and Cartesia, standard OpenAI voice names (`alloy` and so on) map to the model's default voice. Any other value is sent as a voice id.
- `stream_format: "sse"` returns 400.

## How do I transcribe audio?

Upload the file as `multipart/form-data`. The default `model` is `whisper-1`.

```bash
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F "file=@speech.mp3;type=audio/mpeg" \
  -F model=whisper-1
```

- Accepted: flac, mp3, mp4, mpeg, mpga, m4a, ogg, wav, webm, up to 48MB. A model may have a lower limit (for example OpenAI 25MB). Non-audio returns 415, oversized files 413.
- `response_format` is `json` (default), `text` or `verbose_json`. `srt` and `vtt` work on OpenAI-compatible models only.
- Optional parameters such as `diarize` or `timestamp_granularities[]` work only on models that support them. Otherwise you get 400.
- Billing follows audio duration. Silent files are billed too.

## How do I test TTS and STT together?

This script creates speech and transcribes it back.

```python
# pip install openai
# Text to speech, then speech back to text.
import os

from openai import OpenAI

client = OpenAI(api_key=os.environ["PLEUM_API_KEY"], base_url="https://apirouter.pleum.ai/v1")

speech = client.audio.speech.create(
    model="gemini-3.8-flash-tts",
    input="Hello from PleumRouter.",
    voice="Kore",
    response_format="wav",
)
speech.write_to_file("out.wav")

with open("out.wav", "rb") as f:
    transcript = client.audio.transcriptions.create(model="whisper-1", file=f)
print(transcript.text)
```

## How do I connect for realtime voice?

Connect to `wss://apirouter.pleum.ai/v1/realtime?model=<model id>` with an `Authorization: Bearer` header on the handshake (`x-api-key` or `x-goog-api-key` also work). You exchange the selected model's upstream events (OpenAI Realtime or Gemini Live) unchanged. This example is a minimal round trip: text in, text out.

```javascript
// npm install ws
// Save as realtime.mjs and run: node realtime.mjs
import WebSocket from "ws";

const ws = new WebSocket("wss://apirouter.pleum.ai/v1/realtime?model=gpt-realtime-2.1", {
  headers: { Authorization: "Bearer " + process.env.PLEUM_API_KEY },
});

const send = (event) => ws.send(JSON.stringify(event));

ws.on("open", () => {
  send({ type: "session.update", session: { type: "realtime", output_modalities: ["text"] } });
  send({
    type: "conversation.item.create",
    item: { type: "message", role: "user", content: [{ type: "input_text", text: "Say hello." }] },
  });
  send({ type: "response.create" });
});

ws.on("message", (data) => {
  const event = JSON.parse(data.toString());
  if (event.type === "response.output_text.delta") process.stdout.write(event.delta);
  if (event.type === "error") console.error(event.error);
  if (event.type === "response.done" || event.type === "error") ws.close();
});

ws.on("error", (err) => console.error(err.message));
ws.on("close", (code, reason) => console.log("\nclosed", code, reason.toString()));
```

- For voice, set `output_modalities: ["audio"]` and `audio.output.voice`, then use the OpenAI Realtime audio events.
- Gemini Live models (for example `gemini-3.8-live`) use `BidiGenerateContent` frames. The native path for the Google GenAI SDK `live.connect` is supported too. Tools are limited to `functionDeclarations`, and video, image and document input is not accepted.
- Realtime translation is at `/v1/realtime/translations`. Realtime transcription is at `/v1/realtime?intent=transcription`; set the model in the first `session.update` (`session.audio.input.transcription.model`). The client must send it first.

## What are the realtime limits and billing rules?

A session lasts up to 60 minutes, with a 5-minute idle limit, and the first message must arrive within 30 seconds. Credits are held on connect and settled on close: by tokens for OpenAI Realtime, by session duration for Gemini Live, translation and transcription models.

| Close code | What to check |
|---|---|
| 1008 | Model id, API key, key permissions, balance or budget |
| 1013 | Rate limit reached. Slow down, then reconnect. |
| 1011 | Upstream connection failed. Reconnect after a moment. |

Prices are at https://router.pleum.ai/models. For music, see [Music and 3D](music-and-3d.md).

[한국어](../ko/audio.md)
