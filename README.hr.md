<div align="center">

# How to use PleumRouter

**Jedan API ključ za 350+ AI modela — OpenAI-kompatibilan, naplaćuje se u KRW.**

[Web](https://router.pleum.ai) · [Dokumentacija](https://router.pleum.ai/docs) · [Modeli](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter je AI gateway izgrađen za korejsko tržište: jedan ključ (`plm_…`), jedan osnovni URL, 350+ modela — GPT, Claude, Gemini, DeepSeek, Qwen, Solar i više. Govori protokolima **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** i **Google Gemini**, tako da se gotovo svaki agent za kodiranje, IDE plugin i SDK povezuju malom izmjenom konfiguracije. Tekst, ugrađivanja, slika, govor, glazba, video i 3D prolaze kroz isti ključ.

**Zašto PleumRouter?** Umjesto da žonglirate stranim kreditnim karticama i USD računima po pružatelju, jednom **dopunite KRW kredit**, a svaki model vuče iz istog salda. Nema marže na cijene modela ni mjesečne naknade; pri dopuni se naplaćuje naknada platforme. Korejske porezne fakture (세금계산서) izdaju se na zahtjev nakon verifikacije tvrtke, a maskiranje PII-ja može se uključiti za svaki API ključ.

Ovaj repozitorij prikuplja recepte za integraciju koji slijede [službeni cookbook](https://router.pleum.ai/docs/cookbook). Posljednja provjera prema dokumentaciji i aktualnom katalogu modela: 2026-12-22.

> ⚠️ API host je `apirouter.pleum.ai`. Ako ste neki alat postavili sa starim osnovnim URL-om `router.pleum.ai/v1`, promijenite ga.

## Početak

1. [Registrirajte se](https://router.pleum.ai/signup) → Nadzorna ploča → **API Keys** → izdajte ključ (počinje s `plm_`).
2. Usmjerite svoj alat na osnovni URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Neki alati umjesto toga čitaju OPENAI_BASE_URL — ista vrijednost, postavite oba.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Ispitni test:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Aktualne naknade i bonusi pri registraciji nalaze se na [stranici s cijenama](https://router.pleum.ai/docs/pricing).

## Integracije

| Kategorija | Alati |
|---|---|
| [⚡ Pokretač jednom naredbom](#cli) | `pleum` CLI |
| [🤖 Terminalski agenti za kodiranje](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI agenti](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-ovi](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodalni API](#multimodal) | Slike, TTS, STT, Video, Ugrađivanja |
| [🔌 Sve ostalo](#more) | ID-jevi u OpenRouter formatu, LiteLLM proxy, 15+ dodatnih agenata |

---

## <a id="cli"></a>⚡ pleum CLI — najbrži put

Službeni CLI pokreće vašeg omiljenog agenta već povezanog s PleumRouterom.

```bash
npm install -g pleumrouter        # ili: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # prijava kroz preglednik (SSH/CI: pleum login --device)
pleum claude                      # također: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminalni chat REPL
pleum models                      # ispiši sve modele s cijenama
```

Automatsko pokretanje podržano je za: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` primjenjuje svoje postavke samo na to pokretanje. Jedina iznimka je Antigravity (`agy`): njegov `settings.json` mijenja se tijekom rada i vraća pri izlasku.

---

## <a id="terminal"></a>🤖 Terminal / CLI agenti

### Claude Code (Anthropic-kompatibilan)

Claude Code i alati Claude Agent SDK povezuju se preko Anthropic-kompatibilnog `/v1/messages` krajnje točke.

```bash
# ANTHROPIC_BASE_URL je ROOT (bez /v1) — CLI sam dodaje /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # mora biti izričito prazno

claude --model claude-sonnet-5
```

Ako ste prije bili prijavljeni u Claude Code, jednom pokrenite `/logout`, ponovno ga pokrenite i provjerite osnovni URL pomoću `/status`.

> ⚠️ **Nemojte** stavljati `/v1` u `ANTHROPIC_BASE_URL` — postat će `/v1/v1/messages` i neće uspjeti. Pozivi alata i streaming rade od kra do kra, čak i kada se usmjeravaju na OpenAI-kompatibilne modele.

### Codex CLI (Responses API)

Codex se povezuje preko OpenAI Responses API-ja (`/v1/responses`); putanja Chat Completions uklonjena je iz Codexa u veljači 2026.

```toml
# ~/.codex/config.toml
# model / model_provider su ključevi na razini document-root (mora biti iznad [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex dodaje /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex podržava samo Responses API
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
// opencode.json   (ili: /connect → Other)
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

# Goose / OpenHands: prefiksirajte id modela s openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Oba koriste Googleov izvorni `/v1beta` format, pa je osnovni URL korijen bez `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity zanemaruje ključ osim ako `~/.gemini/antigravity-cli/settings.json` ne sadrži `"modelProvider": "gemini"`. `pleum agy` to radi umjesto vas.

---

## <a id="ide"></a>🖥 IDE / GUI agenti

### Cline · Roo Code · Kilo Code · Cursor

Odaberite **OpenAI Compatible** (ili **Custom OpenAI**) kao pružatelja i zalijepite:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Uvijek koristite **OpenAI Compatible utor** — namjenski OpenRouter unos tvrdo je kodiran na openrouter.ai i neće uspjeti. **Cursor** zahtijeva `/v1` u osnovnom URL-u i neprazno polje ključa. **Kilo Code**: ako popis modela ostane prazan, unesite ID modela ručno.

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

Sa `model: AUTODETECT` Continue automatski povlači popis modela.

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

Nazivi polja mogu se razlikovati ovisno o verziji Zeda — provjerite Zed dokumentaciju.

### Claude Desktop · Codex Desktop

**Codex Desktop**: pokrenite `pleum wire codex`. Naredba upisuje namjenski ključ i pružatelja PleumRouter u `~/.codex/config.toml`, nakon čega se korištenje Codexa naplaćuje iz vašeg PleumRouter kredita dok ne pokrenete `pleum unwire codex`.

**Claude Desktop**: uključite razvojni način (Help → Troubleshooting → Enable Developer Mode), otvorite Developer → Configure Third-Party Inference i unesite:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Potpuni vodiči: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-ovi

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
    base_url="https://apirouter.pleum.ai",   # root, bez /v1 — SDK dodaje /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodalno — slika · audio · video

Ove krajnje točke koriste isti ključ. Putanje slijede OpenAI ondje gdje postoji pandan, ali prihvaćeni parametri ovise o modelu — pogledajte [API referencu](https://router.pleum.ai/docs/api). Da biste pronašli druge modele za svaku modalnost, koristite [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Generiranje slike
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Tekst-u-govor (vraća audio bajtove; trošak u X-Cost-Krw zaglavlju)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Govor-u-tekst (multipart učitavanje)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Generiranje videa je asinkrono: POST vraća job_id, zatim anketirajte GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Površina API-ja

| Krajnja točka | Protokol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, alati, vid) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Generiranje · uređivanje slika |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Asinkrona glazba |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Asinkroni video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Asinkroni 3D |
| `GET /v1/models` | Katalog modela (javni) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Više agenata

Većina agenata koji ovdje nisu navedeni radi isto — postavite OpenAI-kompatibilni osnovni URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** i više.

Preko Anthropic-kompatibilnog `/v1/messages`: **claude-code-router** se također povezuje pomoću `ANTHROPIC_BASE_URL`.

**ID-jevi modela**: pronađite ih na `GET /v1/models` ili na [stranici modela](https://router.pleum.ai/models). Continue automatski povlači popis; za OpenCode i neke druge modeli moraju biti upisani u njihovu konfiguracijsku datoteku. ID-jevi u OpenRouter formatu (`openai/gpt-5.5`) automatski se pretvaraju.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent i gptme temelje se na LiteLLM-u i povezuju se izravno — ali ako zadržite LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefiks → OpenAI-kompatibilna ruta
      api_base: https://apirouter.pleum.ai/v1        # NE dodajte /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Doprinos

Jeste li pokrenuli PleumRouter s alatom koji nije ovdje naveden? PR su dobrodošli — dodajte odjeljak s **testiranim** konfiguracijskim isječkom (osnovni URL, env varijabla ključa, format ID-ja modela i sve zamke).

## Licenca

[MIT](LICENSE)
