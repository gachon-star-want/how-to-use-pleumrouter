<div align="center">

# How to use PleumRouter

**Jeden API klíč pro 480+ AI modelů — kompatibilní s OpenAI, fakturováno v KRW.**

[Web](https://pleum.ai) · [Dokumentace](https://pleum.ai/docs) · [Modely](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter je AI brána postavená pro korejský trh: jeden klíč (`plm_…`), jedna základní URL, 480+ modelů od 65 poskytovatelů — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE a další. Mluví protokoly **OpenAI Chat Completions**, **Anthropic Messages** a **OpenAI Responses**, takže téměř každý kódovací agent, IDE plugin a SDK se připojí změnou jednoho řádku konfigurace. Text, embeddingy, obrázky, řeč i video běží přes stejný klíč.

**Proč PleumRouter?** Místo žonglování se zahraničními kreditními kartami a USD fakturami u každého poskytovatele si **jednou dobijete KRW kredit** a každý model — OpenAI, Anthropic, Google a 62 dalších — čerpá ze stejného zůstatku, přičemž jsou k dispozici korejské daňové faktury (세금계산서, korejský daňový doklad). Při registraci dostanete **₩1,000 zdarma**; vaše první dobití odemkne **bonus ₩5,000**. Korejská shoda s PIPA (jihokorejský zákon o ochraně osobních údajů) je zabudovaná.

Tento repozitář shromažďuje **ověřené integrační recepty**. Každý úryvek níže je otestovaný proti živé bráně.

## Začínáme

1. [Registrace](https://pleum.ai/signup) → Nástěnka → **API Keys** → vystavte klíč (začíná `plm_`).
2. Nasměrujte svůj nástroj na základní URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Někteří agenti (OpenCode, Crush) čtou PLEUM_API_KEY — stejný klíč, nastavte oba.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Zkušební volání:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Při registraci dostanete ₩1,000 zdarma a bonus ₩5,000 při prvním dobití.

## Integrace

| Kategorie | Nástroje |
|---|---|
| [⚡ Spouštěč jedním příkazem](#-pleum-cli--nejrychlejší-cesta) | `pleum` CLI |
| [🤖 Termináloví kódovací agenti](#-terminál--cli-agenti) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI agenti](#-ide--gui-agenti) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodální API](#-multimodální--obrázek--zvuk--video) | Obrázky, TTS, STT, Video, Embeddingy |
| [🔌 Vše ostatní](#-více-agentů) | ID ve formátu OpenRouter, LiteLLM proxy, 15+ dalších agentů |

---

## ⚡ pleum CLI — nejrychlejší cesta

Oficiální CLI spustí vašeho oblíbeného agenta už propojeného s PleumRouter. Žádné zásahy do konfiguračních souborů.

```bash
npm install -g pleumrouter        # nebo: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # přihlášení přes prohlížeč, klíč automaticky vystaven a uložen
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminálový chat REPL
pleum models                      # výpis všech modelů včetně cen
```

Podporováno pro auto-spouštění: `claude` · `aider` · `codex` · `goose` · `openhands` (plus konfigurační úryvky pro `opencode` · `crush`). Vaše stávající konfigurace nástrojů se nikdy nemění.

---

## 🤖 Terminál / CLI agenti

### Claude Code (kompatibilní s Anthropic)

Claude Code a nástroje Claude Agent SDK se připojují přes Anthropic-kompatibilní endpoint `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL je ROOT (bez /v1) — CLI si samo přidá /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Oficiální CLI preferuje ANTHROPIC_API_KEY; nastavte obě pro jistotu.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Nedávejte** `/v1` do `ANTHROPIC_BASE_URL` — vznikne `/v1/v1/messages` a volání selže. Volání nástrojů a streamování fungují celou cestu, i při směrování na modely kompatibilní s OpenAI.

### Codex CLI (Responses API)

Codex se připojuje přes OpenAI Responses API (`/v1/responses`); cesta Chat Completions byla z Codexu odstraněna v únoru 2026.

```toml
# ~/.codex/config.toml
# model / model_provider jsou klíče na úrovni document-root (musí být nad [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex přidá /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podporuje pouze Responses API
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
// opencode.json   (nebo: /connect → Other)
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

# Goose / OpenHands: přidejte k ID modelu prefix openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Původní Gemini CLI má slabou podporu externích OpenAI-kompatibilních endpointů; možná budete potřebovat OpenAI-kompatibilní obal nebo fork.

---

## 🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Vyberte **OpenAI Compatible** (nebo **Custom OpenAI**) jako poskytovatele a vložte:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Vždy použijte **OpenAI Compatible slot** — vyhrazená položka OpenRouter je natvrdo svázaná s openrouter.ai a selže. **Cursor** vyžaduje `/v1` v základní URL a neprázdné pole klíče. **Kilo Code** má známý problém (#681), kdy se vlastní základní URL nepředává do výpisu modelů — zadejte ID modelu ručně.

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

S `model: AUTODETECT` Continue stáhne seznam modelů automaticky.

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

Názvy polí se mohou lišit podle verze Zed — zkontrolujte dokumentaci Zed.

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
    base_url="https://router.pleum.ai",   # root, bez /v1 — SDK přidá /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # funguje jakýkoli model PleumRouter
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodální — obrázek · zvuk · video

Všechny modality jsou OpenAI-kompatibilní HTTP endpointy se stejným klíčem. Vyberte model, který modality podporuje, z [`GET /v1/models`](https://pleum.ai/models).

```bash
# Generování obrázku
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Převod textu na řeč (vrací zvukové bajty; cena v hlavičce X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Převod řeči na text (multipart upload)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Generování videa je asynchronní: POST vrátí job_id, pak se dotazujete GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Povrch API

| Endpoint | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streamování, nástroje, vidění) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Generování obrázků |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchronní video |
| `GET /v1/models` | Katalog modelů (veřejný) |
| `GET /v1/credits` | Zůstatek |

---

## 🔌 Více agentů

Většina agentů, kteří tu nejsou vyjmenováni, funguje stejně — nastavte OpenAI-kompatibilní základní URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** a další.

Přes Anthropic-kompatibilní `/v1/messages`: **claude-code-router** se připojí také pomocí `ANTHROPIC_BASE_URL`.

**ID modelů**: najdete je v `GET /v1/models` nebo na [stránce modelů](https://pleum.ai/models). Cline, Continue, OpenCode a další stahují seznam automaticky. ID ve formátu OpenRouter (`openai/gpt-4.1`) se převádějí automaticky.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent a gptme jsou postavené na LiteLLM a připojují se přímo — ale pokud proxy LiteLLM používáte):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # prefix openai/ → OpenAI-kompatibilní cesta
      api_base: https://router.pleum.ai/v1           # NEpřidávejte /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Přispívání

Rozchodili jste PleumRouter s nástrojem, který tu není vyjmenovaný? PR vítáme — přidejte sekci s **otestovaným** konfiguračním úryvkem (základní URL, proměnná s klíčem, formát ID modelu a případná úskalí).

## Licence

[MIT](LICENSE)
