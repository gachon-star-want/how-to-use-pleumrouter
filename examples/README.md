# PleumRouter examples

Runnable scripts and tool config files for the PleumRouter API.
PleumRouter API를 바로 실행해 볼 수 있는 예제와 도구 설정 파일입니다.

> Official docs / 공식 문서: https://router.pleum.ai/docs

> **Most scripts call paid endpoints and spend credit** (listing models does not). Image, audio and video calls can cost much more than a short chat. Check [pricing](https://router.pleum.ai/docs/pricing) first.
> **대부분의 스크립트는 유료 API를 호출하며 크레딧이 차감됩니다**(모델 목록 조회는 제외). 이미지, 음성, 영상 호출은 짧은 채팅보다 비용이 훨씬 클 수 있습니다. 먼저 [요금](https://router.pleum.ai/docs/pricing)을 확인하십시오.

## How do I run an example? / 어떻게 실행합니까?

Create an API key in the dashboard, then set it in your shell. Every script reads `PLEUM_API_KEY`.
대시보드에서 API 키를 만든 뒤 셸에 설정하십시오. 모든 스크립트는 `PLEUM_API_KEY`를 읽습니다.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

```bash
# Python 3.10+
cd examples/python
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python chat.py
```

```bash
# Node.js 22+
cd examples/node
npm install
node chat.mjs
```

```bash
# curl 7.76+
cd examples/curl
./chat.sh
```

The model id is a constant at the top of each script. Change it to any matching id from the [model catalog](https://router.pleum.ai/models).
모델 ID는 각 스크립트 위쪽의 상수입니다. [모델 카탈로그](https://router.pleum.ai/models)에서 용도에 맞는 ID로 바꿔 쓰십시오.

## Python

| File | Purpose | 설명 |
|---|---|---|
| [`chat.py`](python/chat.py) | Chat completion | 채팅 완성을 한 번 호출합니다. |
| [`stream.py`](python/stream.py) | Streaming | 응답을 스트리밍으로 받습니다. |
| [`tool_calling.py`](python/tool_calling.py) | Function calling round trip | 도구 호출과 결과 전달을 보여 줍니다. |
| [`structured_output.py`](python/structured_output.py) | JSON Schema output | JSON Schema 형식으로 답을 받습니다. |
| [`vision.py`](python/vision.py) | Image input | 이미지를 입력으로 보냅니다. |
| [`reasoning.py`](python/reasoning.py) | `reasoning_effort` | 추론 강도를 지정합니다. |
| [`responses_api.py`](python/responses_api.py) | OpenAI Responses API | Responses API를 호출합니다. |
| [`anthropic_messages.py`](python/anthropic_messages.py) | Anthropic SDK | Anthropic SDK로 호출합니다. |
| [`gemini_generate.py`](python/gemini_generate.py) | Google Gen AI SDK | Google Gen AI SDK로 호출합니다. |
| [`embeddings.py`](python/embeddings.py) | Embeddings | 임베딩을 만듭니다. |
| [`image_generate.py`](python/image_generate.py) | Image generation | 이미지를 생성합니다. |
| [`speech.py`](python/speech.py) | Text to speech | 텍스트를 음성 파일로 만듭니다. |
| [`transcribe.py`](python/transcribe.py) | Speech to text | 음성 파일을 받아씁니다. |
| [`video_poll.py`](python/video_poll.py) | Video job and polling | 영상 작업을 만들고 완료까지 조회합니다. |
| [`list_models.py`](python/list_models.py) | List model ids | 모델 ID를 조회합니다. |
| [`request_cost.py`](python/request_cost.py) | Cost of one request | 요청 한 건의 비용을 조회합니다. |
| [`requirements.txt`](python/requirements.txt) | Python dependencies | Python 의존성 목록입니다. |

## Node.js

| File | Purpose | 설명 |
|---|---|---|
| [`package.json`](node/package.json) | Node dependencies | Node 의존성 목록입니다. |
| [`chat.mjs`](node/chat.mjs) | Chat completion | 채팅 완성을 한 번 호출합니다. |
| [`stream.mjs`](node/stream.mjs) | Streaming | 응답을 스트리밍으로 받습니다. |
| [`tool-calling.mjs`](node/tool-calling.mjs) | Function calling round trip | 도구 호출과 결과 전달을 보여 줍니다. |
| [`structured-output.mjs`](node/structured-output.mjs) | JSON Schema output | JSON Schema 형식으로 답을 받습니다. |
| [`image-generate.mjs`](node/image-generate.mjs) | Image generation | 이미지를 생성합니다. |
| [`video-poll.mjs`](node/video-poll.mjs) | Video job and polling | 영상 작업을 만들고 완료까지 조회합니다. |
| [`ai-sdk.mjs`](node/ai-sdk.mjs) | Vercel AI SDK | Vercel AI SDK로 호출합니다. |
| [`list-models.mjs`](node/list-models.mjs) | List model ids | 모델 ID를 조회합니다. |

## curl

| File | Purpose | 설명 |
|---|---|---|
| [`chat.sh`](curl/chat.sh) | Chat Completions | 채팅 완성을 호출합니다. |
| [`messages.sh`](curl/messages.sh) | Anthropic Messages | Messages 형식으로 호출합니다. |
| [`responses.sh`](curl/responses.sh) | OpenAI Responses | Responses 형식으로 호출합니다. |
| [`gemini.sh`](curl/gemini.sh) | Gemini generateContent | Gemini 형식으로 호출합니다. |
| [`image.sh`](curl/image.sh) | Image generation | 이미지를 생성합니다. |
| [`speech.sh`](curl/speech.sh) | Text to speech | 텍스트를 음성 파일로 만듭니다. |
| [`transcribe.sh`](curl/transcribe.sh) | Speech to text | 음성 파일을 받아씁니다. |
| [`video.sh`](curl/video.sh) | Video job and polling (needs `jq`) | 영상 작업을 만들고 조회합니다(`jq` 필요). |
| [`models.sh`](curl/models.sh) | List models | 모델 목록을 조회합니다. |

## Config files / 설정 파일

Copy the part you need into your own config. Do not overwrite an existing file. Replace `plm_xxxxxxxxxxxxxxxx` with your key and never commit a real key.
필요한 부분을 기존 설정에 옮겨 넣으십시오. 기존 파일을 덮어쓰지 마십시오. `plm_xxxxxxxxxxxxxxxx`는 본인 키로 바꾸고, 실제 키는 커밋하지 마십시오.

| File | Purpose | 설명 |
|---|---|---|
| [`claude-code.settings.json`](configs/claude-code.settings.json) | Claude Code: `~/.claude/settings.json` | Claude Code 설정입니다. |
| [`codex.config.toml`](configs/codex.config.toml) | Codex CLI: `~/.codex/config.toml` | Codex CLI 설정입니다. |
| [`opencode.json`](configs/opencode.json) | OpenCode: `opencode.json` | OpenCode 설정입니다. |
| [`crush.json`](configs/crush.json) | Crush: `~/.config/crush/crush.json` | Crush 설정입니다. |
| [`continue.config.yaml`](configs/continue.config.yaml) | Continue: `~/.continue/config.yaml` | Continue 설정입니다. |
| [`zed.settings.json`](configs/zed.settings.json) | Zed: `settings.json` | Zed 설정입니다. |
| [`litellm.config.yaml`](configs/litellm.config.yaml) | LiteLLM proxy | LiteLLM 프록시 설정입니다. |
| [`mcp.json`](configs/mcp.json) | PleumRouter MCP server for MCP clients | MCP 클라이언트 설정입니다. |
| [`claude-code-action.yml`](configs/claude-code-action.yml) | Claude Code GitHub Action workflow | GitHub Actions 워크플로입니다. |
