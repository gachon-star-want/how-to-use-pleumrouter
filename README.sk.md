<div align="center">

# How to use PleumRouter

**Jeden API kľúč pre 350+ AI modelov — kompatibilný s OpenAI, fakturované v KRW.**

[Web](https://router.pleum.ai) · [Dokumentácia](https://router.pleum.ai/docs) · [Modely](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter je AI brána postavená pre kórejský trh: jeden kľúč (`plm_…`), jedna základná URL, 350+ modelov — GPT, Claude, Gemini, DeepSeek, Qwen, Solar a ďalšie. Hovorí protokolmi **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** a **Google Gemini**, takže takmer každý kódovací agent, IDE plugin a SDK sa pripojí drobnou zmenou konfigurácie. Text, embeddingy, obrázky, reč, hudba, video aj 3D idú cez rovnaký kľúč.

**Prečo PleumRouter?** Namiesto žonglovania so zahraničnými kreditnými kartami a USD faktúrami pri každom poskytovateľovi si **raz dobijete KRW kredit** a každý model čerpá z rovnakého zostatku. K cenám modelov sa nepridáva žiadna prirážka a nie je tu mesačný poplatok; pri dobití sa účtuje poplatok platformy. Kórejské daňové faktúry (세금계산서) sa vystavujú na vyžiadanie po overení firmy a maskovanie PII možno zapnúť pre jednotlivé API kľúče.

Tento repozitár zhromažďuje integračné recepty, ktoré sa riadia [oficiálnym cookbookom](https://router.pleum.ai/docs/cookbook). Naposledy overené voči dokumentácii a aktuálnemu katalógu modelov: 2026-12-22.

> ⚠️ API host je `apirouter.pleum.ai`. Ak máte nástroj nastavený so starou základnou URL `router.pleum.ai/v1`, zmeňte ju.

## Začíname

1. [Registrácia](https://router.pleum.ai/signup) → Nástenka → **API Keys** → vystavte kľúč (začína `plm_`).
2. Nasmerujte svoj nástroj na základnú URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Niektoré nástroje namiesto toho čítajú OPENAI_BASE_URL — rovnaká hodnota, nastavte oba.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Skúšobné volanie:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Aktuálne poplatky a registračné bonusy nájdete na [stránke s cenníkom](https://router.pleum.ai/docs/pricing).

## Integrácie

| Kategória | Nástroje |
|---|---|
| [⚡ Spúšťač jedným príkazom](#cli) | `pleum` CLI |
| [🤖 Terminálovi kódovací agenti](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI agenti](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodálne API](#multimodal) | Obrázky, TTS, STT, Video, Embeddingy |
| [🔌 Všetko ostatné](#more) | ID vo formáte OpenRouter, LiteLLM proxy, 15+ ďalších agentov |

---

## <a id="cli"></a>⚡ pleum CLI — najrýchlejšia cesta

Oficiálne CLI spustí vášho obľúbeného agenta už prepojeného s PleumRouter.

```bash
npm install -g pleumrouter        # alebo: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prihlásenie cez prehliadač (SSH/CI: pleum login --device)
pleum claude                      # tiež: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminálový chat REPL
pleum models                      # výpis všetkých modelov vrátane cien
```

Automatické spustenie je podporované pre: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` použije svoje nastavenia len pre dané spustenie. Jedinou výnimkou je Antigravity (`agy`): jeho `settings.json` sa počas behu zmení a pri ukončení sa obnoví.

---

## <a id="terminal"></a>🤖 Terminál / CLI agenti

### Claude Code (kompatibilný s Anthropic)

Claude Code a nástroje Claude Agent SDK sa pripájajú cez Anthropic-kompatibilný endpoint `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL je ROOT (bez /v1) — CLI si samo pridá /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # musí byť výslovne prázdne

claude --model claude-sonnet-5
```

Ak ste už v Claude Code boli prihlásení, spustite raz `/logout`, reštartujte ho a skontrolujte základnú URL pomocou `/status`.

> ⚠️ **Nedávajte** `/v1` do `ANTHROPIC_BASE_URL` — vznikne `/v1/v1/messages` a volanie zlyhá. Volania nástrojov a streamovanie fungujú celú cestu, aj pri smerovaní na modely kompatibilné s OpenAI.

### Codex CLI (Responses API)

Codex sa pripája cez OpenAI Responses API (`/v1/responses`); cesta Chat Completions bola z Codexu odstránená vo februári 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sú kľúče na úrovni document-root (musia byť nad [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex pridá /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podporuje iba Responses API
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
// opencode.json   (alebo: /connect → Other)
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

# Iba Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: pridajte k ID modelu prefix openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Oba používajú natívny formát Google `/v1beta`, takže základná URL je koreň bez `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity kľúč ignoruje, ak `~/.gemini/antigravity-cli/settings.json` neobsahuje `"modelProvider": "gemini"`. `pleum agy` to vyrieši za vás.

---

## <a id="ide"></a>🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Vyberte **OpenAI Compatible** (alebo **Custom OpenAI**) ako poskytovateľa a vložte:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Vždy použite **OpenAI Compatible slot** — vyhradená položka OpenRouter je natvrdo previazaná s openrouter.ai a zlyhá. **Cursor** vyžaduje `/v1` v základnej URL a neprázdne pole kľúča. **Kilo Code**: ak zoznam modelov zostane prázdny, zadajte ID modelu ručne.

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

S `model: AUTODETECT` Continue stiahne zoznam modelov automaticky.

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

Názvy polí sa môžu líšiť podľa verzie Zed — skontrolujte dokumentáciu Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: spustite `pleum wire codex`. Príkaz zapíše vyhradený kľúč a poskytovateľa PleumRouter do `~/.codex/config.toml` a využitie Codexu sa potom účtuje z vášho kreditu PleumRouter, kým nespustíte `pleum unwire codex`.

**Claude Desktop**: zapnite vývojársky režim (Help → Troubleshooting → Enable Developer Mode), otvorte Developer → Configure Third-Party Inference a zadajte:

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
    base_url="https://apirouter.pleum.ai",   # root, bez /v1 — SDK pridá /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodálne — obrázok · zvuk · video

Tieto endpointy používajú rovnaký kľúč. Cesty zodpovedajú OpenAI tam, kde náprotivok existuje, ale prijímané parametre závisia od modelu — pozrite [referenciu API](https://router.pleum.ai/docs/api). Ďalšie modely pre jednotlivé modality nájdete cez [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generovanie obrázka
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Prevod textu na reč (vráti zvukové bajty; cena v hlavičke X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Prevod reči na text (multipart upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Generovanie videa je asynchrónne: POST vráti job_id, potom sa dotazujete GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Povrch API

| Endpoint | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streamovanie, nástroje, videnie) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generovanie · úprava obrázkov |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asynchrónna hudba |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asynchrónne video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asynchrónne 3D |
| `GET /v1/models` | Katalóg modelov (verejný) |
| `GET /v1/credits` | Zostatok |

---

## <a id="more"></a>🔌 Viac agentov

Väčšina agentov, ktorí tu nie sú vymenovaní, funguje rovnako — nastavte OpenAI-kompatibilnú základnú URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** a ďalší.

Cez Anthropic-kompatibilný `/v1/messages`: **claude-code-router** sa pripojí tiež pomocou `ANTHROPIC_BASE_URL`.

**ID modelov**: nájdete ich v `GET /v1/models` alebo na [stránke modelov](https://router.pleum.ai/models). Continue sťahuje zoznam automaticky; OpenCode a niektoré ďalšie potrebujú mať modely zapísané vo svojom konfiguračnom súbore. ID vo formáte OpenRouter (`openai/gpt-5.5`) sa konvertujú automaticky.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent a gptme sú postavení na LiteLLM a pripájajú sa priamo — ale ak používate proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefix openai/ → OpenAI-kompatibilná cesta
      api_base: https://apirouter.pleum.ai/v1        # NEPRIDÁVAJTE /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Prispievanie

Rozchodili ste PleumRouter s nástrojom, ktorý tu nie je vymenovaný? PR vítame — pridajte sekciu s **otestovaným** konfiguračným úryvkom (základná URL, premenná s kľúčom, formát ID modelu a prípadné úskalia).

## Licencia

[MIT](LICENSE)
