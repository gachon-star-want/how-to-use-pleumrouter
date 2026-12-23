<div align="center">

# How to use PleumRouter

**Egy API-kulcs 350+ AI-modellhez — OpenAI-kompatibilis, KRW-ben számlázva.**

[Weboldal](https://router.pleum.ai) · [Dokumentáció](https://router.pleum.ai/docs) · [Modellek](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

A PleumRouter egy, a koreai piacra épített AI-átjáró: egy kulcs (`plm_…`), egy alap-URL, 350+ modell — GPT, Claude, Gemini, DeepSeek, Qwen, Solar és továbbiak. **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** és **Google Gemini** protokollokat beszél, így szinte minden kódoló ágens, IDE-bővítmény és SDK egy kis konfigurációs módosítással csatlakozik. Szöveg, beágyazások, kép, beszéd, zene, videó és 3D mind ugyanazon a kulcson fut.

**Miért érdemes a PleumRoutert választani?** Ahelyett, hogy szolgáltatónként külföldi hitelkártyákkal és USD-számlákkal zsonglőrködne, **egyszer feltölt KRW-kreditet**, és minden modell ugyanabból az egyenlegből merít. A modellárakon nincs felár és nincs havidíj; feltöltéskor platformdíj kerül felszámításra. A koreai adószámlák (세금계산서) cégellenőrzés után, kérésre kerülnek kiállításra, a PII-maszkolás pedig API-kulcsonként bekapcsolható.

Ez a repó a [hivatalos cookbookot](https://router.pleum.ai/docs/cookbook) követő integrációs recepteket gyűjti. Utoljára a dokumentációval és az élő modellkatalógussal egyeztetve: 2026-12-22.

> ⚠️ Az API-gazdagép az `apirouter.pleum.ai`. Ha egy eszközt a régi `router.pleum.ai/v1` alap-URL-lel állított be, módosítsa.

## Kezdés

1. [Regisztráció](https://router.pleum.ai/signup) → Vezérlőpult → **API Keys** → állítsa ki a kulcsot (`plm_` előtaggal kezdődik).
2. Irányítsa az eszközét az alap-URL-re:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Egyes eszközök helyette az OPENAI_BASE_URL-t olvassák — ugyanaz az érték, állítsa be mindkettőt.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Próbahívás:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Az aktuális díjak és regisztrációs bónuszok az [árazási oldalon](https://router.pleum.ai/docs/pricing) találhatók.

## Integrációk

| Kategória | Eszközök |
|---|---|
| [⚡ Egy parancsos indító](#cli) | `pleum` CLI |
| [🤖 Terminálos kódoló ágensek](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI ágensek](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK-k](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Multimodális API](#multimodal) | Képek, TTS, STT, Videó, Beágyazások |
| [🔌 Minden egyéb](#more) | OpenRouter-formátumú azonosítók, LiteLLM proxy, 15+ további ágens |

---

## <a id="cli"></a>⚡ pleum CLI — a leggyorsabb út

A hivatalos CLI a kedvenc ágensét már a PleumRouterhez csatlakoztatva indítja.

```bash
npm install -g pleumrouter        # vagy: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # böngészős bejelentkezés (SSH/CI: pleum login --device)
pleum claude                      # továbbá: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # terminálos chat REPL
pleum models                      # az összes modell listázása árazással
```

Automatikus indítás támogatott: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

A `pleum launch` a beállításait csak az adott futtatásra alkalmazza. Az egyetlen kivétel az Antigravity (`agy`): a `settings.json` fájlja futás közben módosul, kilépéskor pedig visszaáll.

---

## <a id="terminal"></a>🤖 Terminál / CLI ágensek

### Claude Code (Anthropic-kompatibilis)

A Claude Code és a Claude Agent SDK eszközök az Anthropic-kompatibilis `/v1/messages` végponton csatlakoznak.

```bash
# Az ANTHROPIC_BASE_URL a ROOT (/v1 nélkül) — a CLI maga fűzi hozzá a /v1/messages részt.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # kifejezetten üresnek kell lennie

claude --model claude-sonnet-5
```

Ha korábban be volt jelentkezve a Claude Code-ba, futtassa egyszer a `/logout` parancsot, indítsa újra, és ellenőrizze az alap-URL-t a `/status` paranccsal.

> ⚠️ **Ne** tegye a `/v1`-et az `ANTHROPIC_BASE_URL`-be — az `/v1/v1/messages` lesz belőle, és meghiúsul. Az eszközhívások és a streamelés végpontig működnek, még akkor is, ha OpenAI-kompatibilis modellekhez irányítják.

### Codex CLI (Responses API)

A Codex az OpenAI Responses API-n (`/v1/responses`) csatlakozik; a Chat Completions útvonalat 2026 februárjában eltávolították a Codexből.

```toml
# ~/.codex/config.toml
# A model / model_provider document-root szintű kulcsok (a [table] felett kell lenniük).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # A Codex hozzáfűzi a /responses részt → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # A Codex csak a Responses API-t támogatja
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
// opencode.json   (vagy: /connect → Other)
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

# Csak Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: a modellazonosító elé az openai/ előtagot tegye
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Mindkettő a Google natív `/v1beta` formátumát használja, ezért az alap-URL a gyökér, `/v1beta` nélkül.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Az Antigravity figyelmen kívül hagyja a kulcsot, hacsak a `~/.gemini/antigravity-cli/settings.json` nem tartalmazza a `"modelProvider": "gemini"` beállítást. A `pleum agy` ezt elintézi Ön helyett.

---

## <a id="ide"></a>🖥 IDE / GUI ágensek

### Cline · Roo Code · Kilo Code · Cursor

Válassza az **OpenAI Compatible** (vagy **Custom OpenAI**) szolgáltatót, és illessze be:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Mindig az **OpenAI Compatible foglalatot** használja — a dedikált OpenRouter-bejegyzés hardkódolva az openrouter.ai címre mutat, és meghiúsul. A **Cursor** megköveteli a `/v1`-et az alap-URL-ben, és egy nem üres kulcsmezőt. **Kilo Code**: ha a modelllista üres marad, adja meg kézzel a modellazonosítót.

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

A `model: AUTODETECT` beállítással a Continue automatikusan letölti a modelllistát.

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

A mezőnevek a Zed verziójától függően változhatnak — ellenőrizze a Zed dokumentációját.

### Claude Desktop · Codex Desktop

**Codex Desktop**: futtassa a `pleum wire codex` parancsot. Ez egy dedikált kulcsot és a PleumRouter szolgáltatót írja a `~/.codex/config.toml` fájlba, és a Codex-használat ezután a PleumRouter-kreditjéből kerül levonásra, amíg nem futtatja a `pleum unwire codex` parancsot.

**Claude Desktop**: kapcsolja be a Developer Mode-ot (Help → Troubleshooting → Enable Developer Mode), nyissa meg a Developer → Configure Third-Party Inference menüt, és adja meg:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Teljes útmutatók: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDK-k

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
    base_url="https://apirouter.pleum.ai",   # root, /v1 nélkül — az SDK hozzáfűzi a /v1/messages részt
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

## <a id="multimodal"></a>🎨 Multimodális — kép · hang · videó

Ezek a végpontok ugyanazt a kulcsot használják. Az útvonalak az OpenAI-t követik, ahol van megfelelő, de az elfogadott paraméterek a modelltől függenek — lásd az [API-referenciát](https://router.pleum.ai/docs/api). Az egyes modalitásokhoz további modelleket a [`GET /v1/models`](https://router.pleum.ai/models) segítségével találhat.

```bash
# Képgenerálás
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Szövegből beszéd (hangbájtokat ad vissza; a költség az X-Cost-Krw fejlécben)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Beszédből szöveg (multipart feltöltés)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Videógenerálás aszinkron: a POST egy job_id-t ad vissza, majd a GET /v1/jobs/{job_id} lekérdezésével pollingol
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API-felszín

| Végpont | Protokoll |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streamelés, eszközök, látás) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Képgenerálás · szerkesztés |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Aszinkron zene |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Aszinkron videó |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Aszinkron 3D |
| `GET /v1/models` | Modellkatalógus (nyilvános) |
| `GET /v1/credits` | Egyenleg |

---

## <a id="more"></a>🔌 További ágensek

A legtöbb, itt nem szereplő ágens ugyanígy működik — állítsa be az OpenAI-kompatibilis alap-URL-t:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** és továbbiak.

Az Anthropic-kompatibilis `/v1/messages`-en keresztül: a **claude-code-router** is csatlakozik az `ANTHROPIC_BASE_URL` segítségével.

**Modellazonosítók**: a `GET /v1/models` végponton vagy a [modellek oldalán](https://router.pleum.ai/models) találja meg. A Continue automatikusan letölti a listát; az OpenCode és néhány másik eszköz esetében a modelleket be kell írni a konfigurációs fájljukba. Az OpenRouter-formátumú azonosítók (`openai/gpt-5.5`) automatikusan átalakításra kerülnek.

**LiteLLM proxy** (az Aider, OpenHands, Open Interpreter, SWE-agent és a gptme LiteLLM-alapúak, és közvetlenül csatlakoznak — de ha megtartja a LiteLLM proxyt):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ előtag → OpenAI-kompatibilis útvonal
      api_base: https://apirouter.pleum.ai/v1        # NE fűzze hozzá a /chat/completions részt
      api_key: os.environ/PLEUM_API_KEY
```

---

## Közreműködés

Sikerült a PleumRoutert egy itt nem listázott eszközzel működésre bírnia? PR-okat szívesen fogadunk — adjon hozzá egy szakaszt egy **tesztelt** konfigurációs kódrészlettel (alap-URL, kulcs környezeti változója, modellazonosító-formátum és minden buktató).

## Licenc

[MIT](LICENSE)
