# 음성 합성, 받아쓰기, 실시간 음성

PleumRouter는 텍스트 음성 변환(TTS) `POST /v1/audio/speech`, 받아쓰기(STT) `POST /v1/audio/transcriptions`, 실시간 WebSocket `WS /v1/realtime`을 제공합니다. TTS와 STT는 OpenAI Audio API와 호환됩니다.

> 공식 문서: https://router.pleum.ai/docs/api/audio · https://router.pleum.ai/docs/api/realtime

## 텍스트를 음성으로 바꾸려면 어떻게 합니까?

`model`과 `input`을 보냅니다. `voice`를 생략하면 모델의 기본 음성을 씁니다.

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

응답 본문은 JSON이 아니라 오디오 바이트입니다. 비용은 `X-Cost-Krw`, `X-Cost-Usd` 응답 헤더에 있습니다.

- `response_format`(`wav`, `mp3` 등)은 모델마다 다릅니다. 실제 형식은 `Content-Type`으로 확인하십시오.
- `speed`는 0.25~4.0입니다. 모델이 지원하지 않으면 무시하고 `X-Pleum-Ignored-Params` 헤더에 표시합니다.
- `input`은 요청당 최대 100,000자이며 모델별 상한이 더 우선합니다. 예를 들어 `eleven_v3`는 5,000자, `eleven_multilingual_v2`는 10,000자입니다.
- ElevenLabs·Fish Audio·Cartesia는 OpenAI 표준 음성 이름(`alloy` 등)을 모델 기본 음성으로 매핑하고 그 밖의 값은 voice id로 전달합니다.
- `stream_format: "sse"`는 400입니다.

## 음성을 텍스트로 받아쓰려면 어떻게 합니까?

파일을 `multipart/form-data`로 업로드합니다. `model`의 기본값은 `whisper-1`입니다.

```bash
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F "file=@speech.mp3;type=audio/mpeg" \
  -F model=whisper-1
```

- flac, mp3, mp4, mpeg, mpga, m4a, ogg, wav, webm을 받으며 최대 48MB입니다. 모델별 한도가 더 작을 수 있습니다(예: OpenAI 25MB). 오디오가 아니면 415, 크기 초과는 413입니다.
- `response_format`은 `json`(기본), `text`, `verbose_json`이며 `srt`, `vtt`는 OpenAI 호환 모델만 지원합니다.
- `diarize`, `timestamp_granularities[]` 같은 선택 파라미터는 지원하는 모델에만 쓸 수 있고, 지원하지 않으면 400입니다.
- 과금은 오디오 길이 기준입니다. 무음 파일도 과금됩니다.

## TTS와 STT를 한 번에 확인하려면 어떻게 합니까?

아래 스크립트는 음성을 만든 뒤 다시 받아씁니다.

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

## 실시간 음성은 어떻게 연결합니까?

`wss://apirouter.pleum.ai/v1/realtime?model=<모델 ID>`에 연결하고 핸드셰이크에 `Authorization: Bearer` 헤더를 넣습니다(`x-api-key`, `x-goog-api-key`도 가능합니다). 선택한 모델의 업스트림 이벤트(OpenAI Realtime 또는 Gemini Live)를 그대로 주고받습니다. 아래 예시는 텍스트를 보내고 텍스트 응답을 받는 최소 왕복입니다.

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

- 음성을 주고받으려면 `output_modalities: ["audio"]`와 `audio.output.voice`를 설정하고 OpenAI Realtime 오디오 이벤트를 사용하십시오.
- Gemini Live 모델(예: `gemini-3.8-live`)은 `BidiGenerateContent` 프레임을 씁니다. Google GenAI SDK의 `live.connect`용 네이티브 경로도 지원합니다. 도구는 `functionDeclarations`만 쓸 수 있고 영상·이미지·문서 입력은 받지 않습니다.
- 실시간 번역은 `/v1/realtime/translations`, 실시간 전사는 `/v1/realtime?intent=transcription`입니다. 전사 모델은 첫 `session.update`의 `session.audio.input.transcription.model`로 정하며 클라이언트가 먼저 보내야 합니다.

## 실시간 세션의 한도와 과금은 어떻게 됩니까?

세션은 최대 60분, 유휴 5분이며 연결 후 30초 안에 첫 메시지를 보내야 합니다. 연결할 때 크레딧을 동결하고 종료할 때 정산합니다. OpenAI Realtime은 토큰, Gemini Live·번역·전사 모델은 세션 시간 기준입니다.

| 종료 코드 | 확인할 것 |
|---|---|
| 1008 | 모델 ID, API 키, 키 권한, 잔액·예산 |
| 1013 | 요청 한도 초과입니다. 빈도를 낮춰 다시 연결하십시오. |
| 1011 | 업스트림 연결 실패입니다. 잠시 후 다시 연결하십시오. |

단가는 https://router.pleum.ai/models 에서 확인하십시오. 음악은 [음악과 3D](music-and-3d.md)를 참고하십시오.

[English](../en/audio.md)
