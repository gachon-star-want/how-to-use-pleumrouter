<div align="center">

# Jak korzystać z PleumRouter

**Jeden klucz API dla 480+ modeli AI — kompatybilny z OpenAI, rozliczany w KRW.**

[Strona](https://pleum.ai) · [Dokumentacja](https://pleum.ai/docs) · [Modele](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter to bramka AI zbudowana dla koreańskiego rynku: jeden klucz (`plm_…`), jeden bazowy URL, 480+ modeli od 65 dostawców — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE i więcej. Mówi w **OpenAI Chat Completions**, **Anthropic Messages** i **OpenAI Responses**, więc niemal każdy coding agent, wtyczka IDE i SDK łączy się zmianą jednej linii konfiguracji. Tekst, embeddingi, obraz, mowa i wideo przechodzą przez ten sam klucz.

**Dlaczego PleumRouter?** Zamiast żonglować zagranicznymi kartami kredytowymi i fakturami w USD u każdego dostawcy, doładowujesz **jednorazowo kredyt w KRW** i każdy model — OpenAI, Anthropic, Google i 62 kolejne — pobiera z tego samego salda, dostępne są koreańskie faktury podatkowe (세금계산서). Przy rejestracji dostajesz **₩1.000 darmowego kredytu**; pierwsze doładowanie odblokowuje **bonus ₩5.000**. Zgodność z koreańskim PIPA (koreańska ustawa o prywatności) jest wbudowana.

To repozytorium zbiera **zweryfikowane przepisy integracyjne**. Każdy fragment poniżej jest testowany na żywo na bramce.

## Na start

1. [Zarejestruj się](https://pleum.ai/signup) → Panel → **API Keys** → wyemituj klucz (zaczyna się od `plm_`).
2. Skieruj swoje narzędzie na bazowy URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Niektóre agenty (OpenCode, Crush) czytają PLEUM_API_KEY — ten sam klucz, ustaw oba.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Smoke test:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Dostajesz ₩1.000 darmowego kredytu przy rejestracji i bonus ₩5.000 przy pierwszym doładowaniu.

## Integracje

| Kategoria | Narzędzia |
|---|---|
| [⚡ Launcher jedną komendą](#-pleum-cli--najszybsza-ścieżka) | `pleum` CLI |
| [🤖 Terminalowe agenty kodujące](#-terminalowe--cli-agenty) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Agenty IDE / GUI](#-agenty-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodalna API](#-multimodalne--obraz--audio--wideo) | Obrazy, TTS, STT, Wideo, Embeddingi |
| [🔌 Cała reszta](#-więcej-agentów) | ID w stylu OpenRouter, proxy LiteLLM, 15+ kolejnych agentów |

---

## ⚡ pleum CLI — najszybsza ścieżka

Oficjalny CLI uruchamia twojego ulubionego agenta już podłączonego do PleumRouter. Bez dotykania plików konfiguracyjnych.

```bash
npm install -g pleumrouter        # lub: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # logowanie w przeglądarce, klucz autoemitowany i zapisany
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminalowy REPL czatu
pleum models                      # lista wszystkich modeli z cenami
```

Wspierane do auto-launchu: `claude` · `aider` · `codex` · `goose` · `openhands` (plus fragmenty konfiguracji dla `opencode` · `crush`). Twoje istniejące konfiguracje narzędzi nigdy nie są modyfikowane.

---

## 🤖 Terminalowe / CLI agenty

### Claude Code (kompatybilny z Anthropic)

Claude Code i narzędzia Claude Agent SDK łączą się przez endpoint kompatybilny z Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL to ROOT (bez /v1) — CLI sam dopisuje /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Oficjalny CLI preferuje ANTHROPIC_API_KEY; ustaw oba dla pewności.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Nie** wkładaj `/v1` do `ANTHROPIC_BASE_URL` — staje się `/v1/v1/messages` i zawodzi. Tool calls i streaming działają end-to-end, nawet gdy są kierowane do modeli kompatybilnych z OpenAI.

### Codex CLI (Responses API)

Codex łączy się przez OpenAI Responses API (`/v1/responses`); ścieżka Chat Completions została usunięta z Codex w lutym 2026.

```toml
# ~/.codex/config.toml
# model / model_provider to klucze root dokumentu (muszą być nad [tabelą]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex dopisuje /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex wspiera tylko Responses API
```

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx && codex
```

### Aider

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

aider --model openai/gpt-4.1
```

### OpenCode

```jsonc
// opencode.json   (lub: /connect → Other)
{
  "provider": {
    "pleum": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "PleumRouter",
      "options": {
        "baseURL": "https://router.pleum.ai/v1",
        "apiKey": "{env:PLEUM_API_KEY}"
      },
      "models": { "gpt-4.1": {} }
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
      "base_url": "https://router.pleum.ai/v1",
      "api_key": "$PLEUM_API_KEY",
      "models": [{ "id": "gpt-4.1", "name": "gpt-4.1" }]
    }
  }
}
```

### Goose · OpenHands

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx

# Goose / OpenHands: dodaj przedrostek openai/ do id modelu
#   model = openai/gpt-4.1
```

### Gemini CLI

Gemini CLI upstream ma słabe wsparcie dla zewnętrznych endpointów kompatybilnych z OpenAI; możesz potrzebować wrappera lub forka kompatybilnego z OpenAI.

---

## 🖥 Agenty IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Wybierz **OpenAI Compatible** (lub **Custom OpenAI**) jako dostawcę i wklej:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Zawsze używaj **slotu OpenAI Compatible** — dedykowane wejście OpenRouter jest zahardkodowane na openrouter.ai i zawiedzie. **Cursor** wymaga `/v1` w bazowym URL i niepustego pola klucza. **Kilo Code** ma znany problem (#681), gdzie własny bazowy URL nie jest przekazywany do listowania modeli — wpisz ID modelu ręcznie.

### Continue.dev

```yaml
# ~/.continue/config.yaml
models:
  - name: PleumRouter
    provider: openai
    apiBase: https://router.pleum.ai/v1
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
        "api_url": "https://router.pleum.ai/v1",
        "available_models": [
          { "name": "gpt-4.1", "max_tokens": 128000 }
        ]
      }
    }
  }
}
```

Nazwy pól mogą się różnić w zależności od wersji Zed — sprawdź dokumentację Zed.

---

## 📦 SDK

### OpenAI SDK (Python)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://router.pleum.ai/v1",
    api_key="plm_xxxxxxxxxxxxxxxx",
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(resp.choices[0].message.content)
```

### OpenAI SDK (JavaScript / TypeScript)

```ts
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://router.pleum.ai/v1",
  apiKey: "plm_xxxxxxxxxxxxxxxx",
});

const resp = await client.chat.completions.create({
  model: "gpt-4.1",
  messages: [{ role: "user", content: "Hello!" }],
});
console.log(resp.choices[0].message.content);
```

### Anthropic SDK

```python
import anthropic

client = anthropic.Anthropic(
    base_url="https://router.pleum.ai",   # root, bez /v1 — SDK dopisuje /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # każdy model PleumRouter działa
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodalne — obraz · audio · wideo

Wszystkie modalności to endpointy HTTP kompatybilne z OpenAI pod tym samym kluczem. Wybierz model wspierający modalność z [`GET /v1/models`](https://pleum.ai/models).

```bash
# Generowanie obrazów
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Tekst-na-mowę (zwraca bajty audio; koszt w nagłówku X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Mowa-na-tekst (upload multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Generowanie wideo jest asynchroniczne: POST zwraca job_id, potem odpytuj GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Powierzchnia API

| Endpoint | Protokół |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Generowanie obrazów |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchroniczne wideo |
| `GET /v1/models` | Katalog modeli (publiczny) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Więcej agentów

Większość niewymienionych tu agentów działa tak samo — ustaw bazowy URL kompatybilny z OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** i więcej.

Przez `/v1/messages` kompatybilne z Anthropic: **claude-code-router** też łączy się przez `ANTHROPIC_BASE_URL`.

**ID modeli**: znajdź je w `GET /v1/models` lub na [stronie modeli](https://pleum.ai/models). Cline, Continue, OpenCode i inne pobierają listę automatycznie. ID w formacie OpenRouter (`openai/gpt-4.1`) są konwertowane automatycznie.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent i gptme są oparte na LiteLLM i łączą się bezpośrednio — ale jeśli utrzymujesz proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # przedrostek openai/ → trasa OpenAI-compat
      api_base: https://router.pleum.ai/v1           # NIE dodawaj /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Współtworzenie

Udało ci się uruchomić PleumRouter z narzędziem niewymienionym tutaj? PR-y są mile widziane — dodaj sekcję ze **sprawdzonym** fragmentem konfiguracji (bazowy URL, env klucza, format ID modelu i wszelkie haczyki).

## Licencja

[MIT](LICENSE)
