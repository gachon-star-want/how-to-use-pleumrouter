<div align="center">

# How to use PleumRouter

**Jeden API klíč pro 350+ AI modelů — kompatibilní s OpenAI, fakturováno v KRW.**

[Web](https://router.pleum.ai) · [Dokumentace](https://router.pleum.ai/docs) · [Modely](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter je AI brána postavená pro korejský trh: jeden klíč (`plm_…`), jedna základní URL, 350+ modelů — GPT, Claude, Gemini, DeepSeek, Qwen, Solar a další. Mluví protokoly **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** a **Google Gemini**, takže téměř každý kódovací agent, IDE plugin a SDK se připojí drobnou změnou konfigurace. Text, embeddingy, obrázky, řeč, hudba, video i 3D běží přes stejný klíč.

**Proč PleumRouter?** Místo žonglování se zahraničními kreditními kartami a USD fakturami u každého poskytovatele si **jednou dobijete KRW kredit** a každý model čerpá ze stejného zůstatku. K cenám modelů se nepřidává žádná přirážka a není tu měsíční poplatek; při dobití se účtuje poplatek platformy. Korejské daňové faktury (세금계산서) se vystavují na vyžádání po ověření firmy a maskování PII lze zapnout pro jednotlivé API klíče.

Tento repozitář shromažďuje integrační recepty, které se řídí [oficiálním cookbookem](https://router.pleum.ai/docs/cookbook). Naposledy ověřeno proti dokumentaci a aktuálnímu katalogu modelů: 2026-12-22.

> ⚠️ API host je `apirouter.pleum.ai`. Pokud máte nástroj nastavený se starou základní URL `router.pleum.ai/v1`, změňte ji.

## Začínáme

1. [Registrace](https://router.pleum.ai/signup) → Nástěnka → **API Keys** → vystavte klíč (začíná `plm_`).
2. Nasměrujte svůj nástroj na základní URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Některé nástroje místo toho čtou OPENAI_BASE_URL — stejná hodnota, nastavte oba.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Zkušební volání:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Aktuální poplatky a registrační bonusy najdete na [stránce s ceníkem](https://router.pleum.ai/docs/pricing).

## Integrace

| Kategorie | Nástroje |
|---|---|
| [⚡ Spouštěč jedním příkazem](#cli) | `pleum` CLI |
| [🤖 Termináloví kódovací agenti](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI agenti](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodální API](#multimodal) | Obrázky, TTS, STT, Video, Embeddingy |
| [🔌 Vše ostatní](#more) | ID ve formátu OpenRouter, LiteLLM proxy, 15+ dalších agentů |

---

## <a id="cli"></a>⚡ pleum CLI — nejrychlejší cesta

Oficiální CLI spustí vašeho oblíbeného agenta už propojeného s PleumRouter.

```bash
npm install -g pleumrouter        # nebo: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # přihlášení přes prohlížeč (SSH/CI: pleum login --device)
pleum claude                      # také: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminálový chat REPL
pleum models                      # výpis všech modelů včetně cen
```

Automatické spuštění je podporováno pro: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` použije svá nastavení jen pro dané spuštění. Jedinou výjimkou je Antigravity (`agy`): jeho `settings.json` se po dobu běhu změní a při ukončení se obnoví.

---

## <a id="terminal"></a>🤖 Terminál / CLI agenti

### Claude Code (kompatibilní s Anthropic)

Claude Code a nástroje Claude Agent SDK se připojují přes Anthropic-kompatibilní endpoint `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL je ROOT (bez /v1) — CLI si samo přidá /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # musí být výslovně prázdné

claude --model claude-sonnet-5
```

Pokud jste už v Claude Code byli přihlášeni, spusťte jednou `/logout`, restartujte ho a zkontrolujte základní URL pomocí `/status`.

> ⚠️ **Nedávejte** `/v1` do `ANTHROPIC_BASE_URL` — vznikne `/v1/v1/messages` a volání selže. Volání nástrojů a streamování fungují celou cestu, i při směrování na modely kompatibilní s OpenAI.

### Codex CLI (Responses API)

Codex se připojuje přes OpenAI Responses API (`/v1/responses`); cesta Chat Completions byla z Codexu odstraněna v únoru 2026.

```toml
# ~/.codex/config.toml
# model / model_provider jsou klíče na úrovni document-root (musí být nad [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex přidá /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podporuje pouze Responses API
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
// opencode.json   (nebo: /connect → Other)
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

# Pouze Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: přidejte k ID modelu prefix openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Oba používají nativní formát Google `/v1beta`, takže základní URL je kořen bez `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity klíč ignoruje, pokud `~/.gemini/antigravity-cli/settings.json` neobsahuje `"modelProvider": "gemini"`. `pleum agy` to vyřeší za vás.

---

## <a id="ide"></a>🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Vyberte **OpenAI Compatible** (nebo **Custom OpenAI**) jako poskytovatele a vložte:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Vždy použijte **OpenAI Compatible slot** — vyhrazená položka OpenRouter je natvrdo svázaná s openrouter.ai a selže. **Cursor** vyžaduje `/v1` v základní URL a neprázdné pole klíče. **Kilo Code**: pokud seznam modelů zůstane prázdný, zadejte ID modelu ručně.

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

S `model: AUTODETECT` Continue stáhne seznam modelů automaticky.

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

Názvy polí se mohou lišit podle verze Zed — zkontrolujte dokumentaci Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: spusťte `pleum wire codex`. Příkaz zapíše vyhrazený klíč a poskytovatele PleumRouter do `~/.codex/config.toml` a využití Codexu se pak účtuje z vašeho kreditu PleumRouter, dokud nespustíte `pleum unwire codex`.

**Claude Desktop**: zapněte vývojářský režim (Help → Troubleshooting → Enable Developer Mode), otevřete Developer → Configure Third-Party Inference a zadejte:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Úplné návody: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root, bez /v1 — SDK přidá /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodální — obrázek · zvuk · video

Tyto endpointy používají stejný klíč. Cesty odpovídají OpenAI tam, kde protějšek existuje, ale přijímané parametry závisí na modelu — viz [referenci API](https://router.pleum.ai/docs/api). Další modely pro jednotlivé modality najdete přes [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generování obrázku
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Převod textu na řeč (vrací zvukové bajty; cena v hlavičce X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Převod řeči na text (multipart upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Generování videa je asynchronní: POST vrátí job_id, pak se dotazujete GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Povrch API

| Endpoint | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streamování, nástroje, vidění) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generování · úpravy obrázků |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynchronní hudba |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchronní video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynchronní 3D |
| `GET /v1/models` | Katalog modelů (veřejný) |
| `GET /v1/credits` | Zůstatek |

---

## <a id="more"></a>🔌 Více agentů

Většina agentů, kteří tu nejsou vyjmenováni, funguje stejně — nastavte OpenAI-kompatibilní základní URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** a další.

Přes Anthropic-kompatibilní `/v1/messages`: **claude-code-router** se připojí také pomocí `ANTHROPIC_BASE_URL`.

**ID modelů**: najdete je v `GET /v1/models` nebo na [stránce modelů](https://router.pleum.ai/models). Continue stahuje seznam automaticky; OpenCode a některé další potřebují mít modely zapsané ve svém konfiguračním souboru. ID ve formátu OpenRouter (`openai/gpt-5.5`) se převádějí automaticky.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent a gptme jsou postavené na LiteLLM a připojují se přímo — ale pokud proxy LiteLLM používáte):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefix openai/ → OpenAI-kompatibilní cesta
      api_base: https://apirouter.pleum.ai/v1        # NEPŘIDÁVEJTE /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Přispívání

Rozchodili jste PleumRouter s nástrojem, který tu není vyjmenovaný? PR vítáme — přidejte sekci s **otestovaným** konfiguračním úryvkem (základní URL, proměnná s klíčem, formát ID modelu a případná úskalí).

## Licence

[MIT](LICENSE)
