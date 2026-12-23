<div align="center">

# Jak korzystać z PleumRouter

**Jeden klucz API dla 350+ modeli AI — kompatybilny z OpenAI, rozliczany w KRW.**

[Strona](https://router.pleum.ai) · [Dokumentacja](https://router.pleum.ai/docs) · [Modele](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter to bramka AI zbudowana dla koreańskiego rynku: jeden klucz (`plm_…`), jeden bazowy URL, 350+ modeli — GPT, Claude, Gemini, DeepSeek, Qwen, Solar i więcej. Mówi w **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** i **Google Gemini**, więc niemal każdy coding agent, wtyczka IDE i SDK łączy się po drobnej zmianie w konfiguracji. Tekst, embeddingi, obraz, mowa, muzyka, wideo i 3D przechodzą przez ten sam klucz.

**Dlaczego PleumRouter?** Zamiast żonglować zagranicznymi kartami kredytowymi i fakturami w USD u każdego dostawcy, doładowujesz **jednorazowo kredyt w KRW** i każdy model pobiera z tego samego salda. Nie ma narzutu na ceny modeli ani miesięcznego abonamentu; przy doładowaniu naliczana jest opłata platformy. Koreańskie faktury podatkowe (세금계산서) są wystawiane na żądanie po weryfikacji firmy, a maskowanie PII można włączyć dla każdego klucza API.

To repozytorium zbiera przepisy integracyjne zgodne z [oficjalnym cookbookiem](https://router.pleum.ai/docs/cookbook). Ostatnio sprawdzone z dokumentacją i aktualnym katalogiem modeli: 2026-12-22.

> ⚠️ Host API to `apirouter.pleum.ai`. Jeśli narzędzie zostało skonfigurowane ze starym bazowym URL `router.pleum.ai/v1`, zmień go.

## Na start

1. [Zarejestruj się](https://router.pleum.ai/signup) → Panel → **API Keys** → wyemituj klucz (zaczyna się od `plm_`).
2. Skieruj swoje narzędzie na bazowy URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Niektóre narzędzia czytają zamiast tego OPENAI_BASE_URL — ta sama wartość, ustaw oba.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Smoke test:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Aktualne opłaty i bonusy za rejestrację znajdziesz na [stronie z cennikiem](https://router.pleum.ai/docs/pricing).

## Integracje

| Kategoria | Narzędzia |
|---|---|
| [⚡ Launcher jedną komendą](#cli) | `pleum` CLI |
| [🤖 Terminalowi agenci kodujący](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agenci IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalna API](#multimodal) | Obrazy, TTS, STT, Wideo, Embeddingi |
| [🔌 Cała reszta](#more) | ID w stylu OpenRouter, proxy LiteLLM, 15+ kolejnych agentów |

---

## <a id="cli"></a>⚡ pleum CLI — najszybsza ścieżka

Oficjalny CLI uruchamia twojego ulubionego agenta już podłączonego do PleumRouter.

```bash
npm install -g pleumrouter        # lub: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # logowanie w przeglądarce (SSH/CI: pleum login --device)
pleum claude                      # także: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminalowy REPL czatu
pleum models                      # lista wszystkich modeli z cenami
```

Automatyczne uruchamianie obsługiwane dla: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` stosuje swoje ustawienia tylko do tego uruchomienia. Jedynym wyjątkiem jest Antigravity (`agy`): jego `settings.json` jest zmieniany na czas działania i przywracany przy wyjściu.

---

## <a id="terminal"></a>🤖 Terminalowe / CLI agenty

### Claude Code (kompatybilny z Anthropic)

Claude Code i narzędzia Claude Agent SDK łączą się przez endpoint kompatybilny z Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL to ROOT (bez /v1) — CLI sam dopisuje /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # musi być jawnie pusty

claude --model claude-sonnet-5
```

Jeśli wcześniej nastąpiło logowanie w Claude Code, uruchom raz `/logout`, zrestartuj go i sprawdź bazowy URL poleceniem `/status`.

> ⚠️ **Nie** wkładaj `/v1` do `ANTHROPIC_BASE_URL` — staje się `/v1/v1/messages` i zawodzi. Tool calls i streaming działają end-to-end, nawet gdy są kierowane do modeli kompatybilnych z OpenAI.

### Codex CLI (Responses API)

Codex łączy się przez OpenAI Responses API (`/v1/responses`); ścieżka Chat Completions została usunięta z Codex w lutym 2026.

```toml
# ~/.codex/config.toml
# model / model_provider to klucze root dokumentu (muszą być nad [tabelą]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex dopisuje /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex wspiera tylko Responses API
supports_websockets = false
```

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx && codex
```

### Aider

```bash
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

aider --model openai/gpt-5.5
```

### OpenCode

```jsonc
// opencode.json   (lub: /connect → Other)
{
  "$schema": "https://opencode.ai/config.json",
  "model": "pleum/gpt-6-sol",
  "provider": {
    "pleum": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "PleumRouter",
      "options": {
        "baseURL": "https://apirouter.pleum.ai/v1",
        "apiKey": "{env:PLEUM_API_KEY}"
      },
      "models": { "gpt-6-sol": {}, "claude-sonnet-5": {} }
    }
  }
}
```

### Crush

```jsonc
// crush.json
{
  "providers": {
    "pleum": {
      "type": "openai-compat",
      "base_url": "https://apirouter.pleum.ai/v1",
      "api_key": "$PLEUM_API_KEY",
      "models": [{ "id": "gpt-5.5", "name": "gpt-5.5" }]
    }
  }
}
```

### Goose · OpenHands

```bash
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

# Tylko Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: dodaj przedrostek openai/ do id modelu
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Oba używają natywnego formatu Google `/v1beta`, więc bazowy URL to root bez `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignoruje klucz, jeśli `~/.gemini/antigravity-cli/settings.json` nie zawiera `"modelProvider": "gemini"`. `pleum agy` załatwia to za ciebie.

---

## <a id="ide"></a>🖥 Agenty IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Wybierz **OpenAI Compatible** (lub **Custom OpenAI**) jako dostawcę i wklej:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Zawsze używaj **slotu OpenAI Compatible** — dedykowane wejście OpenRouter jest zahardkodowane na openrouter.ai i zawiedzie. **Cursor** wymaga `/v1` w bazowym URL i niepustego pola klucza. **Kilo Code**: jeśli lista modeli pozostaje pusta, wpisz ID modelu ręcznie.

### Continue.dev

```yaml
# ~/.continue/config.yaml
models:
  - name: PleumRouter
    provider: openai
    apiBase: https://apirouter.pleum.ai/v1
    apiKey: plm_xxxxxxxxxxxxxxxx
    model: AUTODETECT
```

Przy `model: AUTODETECT` Continue pobiera listę modeli automatycznie.

### Zed

```jsonc
// Zed settings.json
{
  "language_models": {
    "openai_compatible": {
      "PleumRouter": {
        "api_url": "https://apirouter.pleum.ai/v1",
        "available_models": [
          { "name": "gpt-5.5", "max_tokens": 1050000 }
        ]
      }
    }
  }
}
```

Nazwy pól mogą się różnić w zależności od wersji Zed — sprawdź dokumentację Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: uruchom `pleum wire codex`. Polecenie zapisuje dedykowany klucz i dostawcę PleumRouter w `~/.codex/config.toml`, a użycie Codex jest odtąd rozliczane z twojego kredytu PleumRouter, dopóki nie uruchomisz `pleum unwire codex`.

**Claude Desktop**: włącz tryb deweloperski (Help → Troubleshooting → Enable Developer Mode), otwórz Developer → Configure Third-Party Inference i wpisz:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Pełne przewodniki: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK

### OpenAI SDK (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://apirouter.pleum.ai/v1",
    api_key="plm_xxxxxxxxxxxxxxxx",
)

resp = client.chat.completions.create(
    model="gpt-5.5",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

### OpenAI SDK (JavaScript / TypeScript)

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://apirouter.pleum.ai/v1",
  apiKey: "plm_xxxxxxxxxxxxxxxx",
});

const resp = await client.chat.completions.create({
  model: "gpt-5.5",
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(resp.choices[0].message.content);
```

### Anthropic SDK

```python
import anthropic

client = anthropic.Anthropic(
    base_url="https://apirouter.pleum.ai",   # root, bez /v1 — SDK dopisuje /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

### Google Gen AI SDK

```python
from google import genai

client = genai.Client(
    api_key="plm_xxxxxxxxxxxxxxxx",
    http_options=genai.types.HttpOptions(
        base_url="https://apirouter.pleum.ai", api_version="v1beta"
    ),
)

resp = client.models.generate_content(model="gemini-3.8-flash", contents="Hello!")
print(resp.text)
```

---

## <a id="multimodal"></a>🎨 Multimodalne — obraz · audio · wideo

Te endpointy używają tego samego klucza. Ścieżki są zgodne z OpenAI tam, gdzie istnieje odpowiednik, ale akceptowane parametry zależą od modelu — zobacz [dokumentację API](https://router.pleum.ai/docs/api). Aby znaleźć inne modele dla każdej modalności, użyj [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generowanie obrazów
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekst-na-mowę (zwraca bajty audio; koszt w nagłówku X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Mowa-na-tekst (upload multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Generowanie wideo jest asynchroniczne: POST zwraca job_id, potem odpytuj GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Powierzchnia API

| Endpoint | Protokół |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generowanie · edycja obrazów |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynchroniczna muzyka |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchroniczne wideo |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynchroniczne 3D |
| `GET /v1/models` | Katalog modeli (publiczny) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Więcej agentów

Większość niewymienionych tu agentów działa tak samo — ustaw bazowy URL kompatybilny z OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** i więcej.

Przez `/v1/messages` kompatybilne z Anthropic: **claude-code-router** też łączy się przez `ANTHROPIC_BASE_URL`.

**ID modeli**: znajdź je w `GET /v1/models` lub na [stronie modeli](https://router.pleum.ai/models). Continue pobiera listę automatycznie; OpenCode i niektóre inne wymagają wpisania modeli w ich pliku konfiguracyjnym. ID w formacie OpenRouter (`openai/gpt-5.5`) są konwertowane automatycznie.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent i gptme są oparte na LiteLLM i łączą się bezpośrednio — ale jeśli utrzymujesz proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # przedrostek openai/ → trasa OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # NIE dodawaj /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Współtworzenie

Udało ci się uruchomić PleumRouter z narzędziem niewymienionym tutaj? PR-y są mile widziane — dodaj sekcję ze **sprawdzonym** fragmentem konfiguracji (bazowy URL, env klucza, format ID modelu i wszelkie haczyki).

## Licencja

[MIT](LICENSE)
