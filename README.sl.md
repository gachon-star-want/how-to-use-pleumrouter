<div align="center">

# How to use PleumRouter

**En API-ključ za 350+ AI-modelov — združljiv z OpenAI, zaračunava se v KRW.**

[Spletišče](https://router.pleum.ai) · [Dokumentacija](https://router.pleum.ai/docs) · [Modeli](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter je AI prehod, zgrajen za korejski trg: en ključ (`plm_…`), en osnovni URL, 350+ modelov — GPT, Claude, Gemini, DeepSeek, Qwen, Solar in več. Govori protokole **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** in **Google Gemini**, tako da se skoraj vsak agent za kodiranje, vtičnik IDE in SDK poveže z manjšo spremembo konfiguracije. Besedilo, vdelave, slika, govor, glasba, video in 3D tečejo skozi isti ključ.

**Zakaj PleumRouter?** Namesto da žonglirate s tujimi kreditnimi karticami in računi v USD pri vsakem ponudniku, **enkrat napolnite KRW-kredit**, vsak model pa črpa iz istega stanja. Na cene modelov ni pribitka in ni mesečne naročnine; ob polnitvi se zaračuna provizija platforme. Korejski davčni računi (세금계산서) se izdajo na zahtevo po preverjanju podjetja, maskiranje PII pa je mogoče vklopiti za posamezen API-ključ.

Ta shramba zbira recepte za integracijo, ki sledijo [uradnemu cookbooku](https://router.pleum.ai/docs/cookbook). Nazadnje preverjeno z dokumentacijo in trenutnim katalogom modelov: 2026-12-22.

> ⚠️ Gostitelj API je `apirouter.pleum.ai`. Če ste orodje nastavili s starim osnovnim URL-jem `router.pleum.ai/v1`, ga spremenite.

## Začetek

1. [Registrirajte se](https://router.pleum.ai/signup) → Nadzorna plošča → **API Keys** → izstavite ključ (začne se z `plm_`).
2. Usmerite svoje orodje na osnovni URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Nekatera orodja namesto tega berejo OPENAI_BASE_URL — ista vrednost, nastavite oba.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Preizkusni klic:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Trenutne provizije in bonusi ob registraciji so na [strani s cenami](https://router.pleum.ai/docs/pricing).

## Integracije

| Kategorija | Orodja |
|---|---|
| [⚡ Zaganjalnik z enim ukazom](#cli) | `pleum` CLI |
| [🤖 Terminalski agenti za kodiranje](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agenti IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-ji](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalni API](#multimodal) | Slike, TTS, STT, Video, Vdelave |
| [🔌 Vse ostalo](#more) | ID-ji v obliki OpenRouter, LiteLLM proxy, 15+ dodatnih agentov |

---

## <a id="cli"></a>⚡ pleum CLI — najhitrejša pot

Uradni CLI zažene vašega najljubšega agenta, ki je že povezan s PleumRouterjem.

```bash
npm install -g pleumrouter        # ali: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prijava prek brskalnika (SSH/CI: pleum login --device)
pleum claude                      # tudi: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminalni klepet REPL
pleum models                      # izpiši vse modele s cenami
```

Samodejni zagon je podprt za: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` uporabi svoje nastavitve samo za ta zagon. Edina izjema je Antigravity (`agy`): njegova datoteka `settings.json` se med izvajanjem spremeni in ob izhodu obnovi.

---

## <a id="terminal"></a>🤖 Terminal / CLI agenti

### Claude Code (združljiv z Anthropic)

Claude Code in orodja Claude Agent SDK se povezujejo prek končne točke, združljive z Anthropic: `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL je ROOT (brez /v1) — CLI sam doda /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # mora biti izrecno prazno

claude --model claude-sonnet-5
```

Če ste bili prej prijavljeni v Claude Code, enkrat zaženite `/logout`, ga znova zaženite in preverite osnovni URL z `/status`.

> ⚠️ **Ne** dajajte `/v1` v `ANTHROPIC_BASE_URL` — nastalo bo `/v1/v1/messages` in klic bo spodletel. Klici orodij in pretočnost delujejo od konca do konca, tudi ko usmerjate na modele, združljive z OpenAI.

### Codex CLI (Responses API)

Codex se povezuje prek OpenAI Responses API (`/v1/responses`); pot Chat Completions je bila iz Codexa odstranjena februarja 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sta ključa na ravni document-root (morata biti nad [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex doda /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podpira samo Responses API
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
// opencode.json   (ali: /connect → Other)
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

# Samo za Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: dodajte predpono openai/ ID-ju modela
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Oba uporabljata Googlovo izvorno obliko `/v1beta`, zato je osnovni URL koren brez `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity prezre ključ, če `~/.gemini/antigravity-cli/settings.json` ne vsebuje `"modelProvider": "gemini"`. `pleum agy` to uredi namesto vas.

---

## <a id="ide"></a>🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Izberite **OpenAI Compatible** (ali **Custom OpenAI**) kot ponudnika in prilepite:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Vedno uporabite **režo OpenAI Compatible** — namenski vnos OpenRouter je trdo kodiran na openrouter.ai in bo spodletel. **Cursor** zahteva `/v1` v osnovnem URL-ju in neprazno polje ključa. **Kilo Code**: če seznam modelov ostane prazen, ročno vnesite ID modela.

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

Z `model: AUTODETECT` Continue samodejno pridobi seznam modelov.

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

Imena polj se lahko razlikujejo glede na različico Zed — preverite dokumentacijo Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: zaženite `pleum wire codex`. Ukaz v `~/.codex/config.toml` zapiše namenski ključ in ponudnika PleumRouter, nato pa se uporaba Codexa zaračunava iz vašega kredita PleumRouter, dokler ne zaženete `pleum unwire codex`.

**Claude Desktop**: vklopite razvijalski način (Help → Troubleshooting → Enable Developer Mode), odprite Developer → Configure Third-Party Inference in vnesite:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Celotna vodnika: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-ji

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
    base_url="https://apirouter.pleum.ai",   # root, brez /v1 — SDK doda /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalno — slika · zvok · video

Te končne točke uporabljajo isti ključ. Poti sledijo OpenAI, kjer obstaja ustreznica, vendar so sprejeti parametri odvisni od modela — glejte [referenco API](https://router.pleum.ai/docs/api). Za iskanje drugih modelov za posamezno modalnost uporabite [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Ustvarjanje slike
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Besedilo-v-govor (vrne zvočne bajte; strošek v glavi X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Govor-v-besedilo (prenos več delov / multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Ustvarjanje videa je asinhrono: POST vrne job_id, nato anketirajte GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Površina API

| Končna točka | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (pretočnost, orodja, vid) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Ustvarjanje · urejanje slik |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asinhrona glasba |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinhroni video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asinhroni 3D |
| `GET /v1/models` | Katalog modelov (javni) |
| `GET /v1/credits` | Stanje |

---

## <a id="more"></a>🔌 Več agentov

Večina agentov, ki tukaj niso navedeni, deluje enako — nastavite osnovni URL, združljiv z OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** in več.

Prek končne točke, združljive z Anthropic `/v1/messages`: **claude-code-router** se poveže tudi z `ANTHROPIC_BASE_URL`.

**ID-ji modelov**: poiščite jih na `GET /v1/models` ali na [strani modelov](https://router.pleum.ai/models). Continue samodejno pridobi seznam; pri OpenCode in nekaterih drugih je treba modele vpisati v njihovo konfiguracijsko datoteko. ID-ji v obliki OpenRouter (`openai/gpt-5.5`) se samodejno pretvorijo.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent in gptme temeljijo na LiteLLM in se povezujejo neposredno — toda če obdržite proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # predpona openai/ → OpenAI-združljiva pot
      api_base: https://apirouter.pleum.ai/v1        # NE dodajajte /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Prispevanje

Ali ste zagnali PleumRouter z orodjem, ki tukaj ni navedeno? PR so dobrodošli — dodajte razdelek z **preizkušenim** konfiguracijskim izrezkom (osnovni URL, env spremenljivka ključa, oblika ID-ja modela in morebitne pasti).

## Licenca

[MIT](LICENSE)
