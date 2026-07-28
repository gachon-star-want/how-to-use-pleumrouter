<div align="center">

# How to use PleumRouter

**Egy API-kulcs 480+ AI-modellhez — OpenAI-kompatibilis, KRW-ben számlázva.**

[Weboldal](https://pleum.ai) · [Dokumentáció](https://pleum.ai/docs) · [Modellek](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

A PleumRouter egy, a koreai piacra épített AI-átjáró: egy kulcs (`plm_…`), egy alap-URL, 480+ modell 65 szolgáltatótól — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE és továbbiak. **OpenAI Chat Completions**, **Anthropic Messages** és **OpenAI Responses** protokollokat beszél, így szinte minden kódoló ágens, IDE-bővítmény és SDK egyetlen konfigurációs sor módosításával csatlakozik. Szöveg, beágyazások, kép, beszéd és videó mind ugyanazon a kulcson fut.

**Miért érdemes a PleumRoutert választani?** Ahelyett, hogy szolgáltatónként külföldi hitelkártyákkal és USD-számlákkal zsonglőrködne, **egyszer feltölt KRW-kreditet**, és minden modell — OpenAI, Anthropic, Google és még 62 — ugyanabból az egyenlegből merít, miközben koreai adószámlák (세금계산서, koreai adódokumentum) is elérhetők. Regisztrációkor **₩1,000 ingyenes kreditet** kap; az első feltöltése **₩5,000 bónuszt** old fel. A koreai PIPA-megfelelőség (dél-koreai adatvédelmi törvény) beépített.

Ez a repó **ellenőrzött integrációs recepteket** gyűjt. Az alábbi minden kódrészlet a valós átjáróval szemben lett tesztelve.

## Kezdés

1. [Regisztráció](https://pleum.ai/signup) → Vezérlőpult → **API Keys** → állítsa ki a kulcsot (`plm_` előtaggal kezdődik).
2. Irányítsa az eszközét az alap-URL-re:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Egyes ágensek (OpenCode, Crush) a PLEUM_API_KEY-t olvassák — ugyanaz a kulcs, állítsa be mindkettőt.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Próbahívás:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Regisztrációkor ₩1,000 ingyenes kreditet kap, első feltöltésekor pedig ₩5,000 bónuszt.

## Integrációk

| Kategória | Eszközök |
|---|---|
| [⚡ Egy parancsos indító](#-pleum-cli--a-leggyorsabb-út) | `pleum` CLI |
| [🤖 Terminálos kódoló ágensek](#-terminál--cli-ágensek) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI ágensek](#-ide--gui-ágensek) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK-k](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Multimodális API](#-multimodális--kép--hang--videó) | Képek, TTS, STT, Videó, Beágyazások |
| [🔌 Minden egyéb](#-további-ágensek) | OpenRouter-formátumú azonosítók, LiteLLM proxy, 15+ további ágens |

---

## ⚡ pleum CLI — a leggyorsabb út

A hivatalos CLI a kedvenc ágensét már a PleumRouterhez csatlakoztatva indítja. Konfigurációs fájlokat nem módosít.

```bash
npm install -g pleumrouter        # vagy: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # böngészős bejelentkezés, a kulcs automatikusan kiállítva és mentve
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # terminálos chat REPL
pleum models                      # az összes modell listázása árazással
```

Automatikus indítás támogatott: `claude` · `aider` · `codex` · `goose` · `openhands` (valamint konfigurációs kódrészletek `opencode` · `crush` ágensekhez). A meglévő eszközkonfigurációit sosem módosítja.

---

## 🤖 Terminál / CLI ágensek

### Claude Code (Anthropic-kompatibilis)

A Claude Code és a Claude Agent SDK eszközök az Anthropic-kompatibilis `/v1/messages` végponton csatlakoznak.

```bash
# Az ANTHROPIC_BASE_URL a ROOT (/v1 nélkül) — a CLI maga fűzi hozzá a /v1/messages részt.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# A hivatalos CLI az ANTHROPIC_API_KEY-t részesíti előnyben; a biztonság kedvéért állítsa be mindkettőt.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Ne** tegye a `/v1`-et az `ANTHROPIC_BASE_URL`-be — az `/v1/v1/messages` lesz belőle, és meghiúsul. Az eszközhívások és a streamelés végpontig működnek, még akkor is, ha OpenAI-kompatibilis modellekhez irányítják.

### Codex CLI (Responses API)

A Codex az OpenAI Responses API-n (`/v1/responses`) csatlakozik; a Chat Completions útvonalat 2026 februárjában eltávolították a Codexből.

```toml
# ~/.codex/config.toml
# A model / model_provider document-root szintű kulcsok (a [table] felett kell lenniük).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # A Codex hozzáfűzi a /responses részt → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # A Codex csak a Responses API-t támogatja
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
// opencode.json   (vagy: /connect → Other)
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

# Goose / OpenHands: a modellazonosító elé az openai/ előtagot tegye
#   model = openai/gpt-4.1
```

### Gemini CLI

A felsőáram Gemini CLI gyengén támogatja a külső OpenAI-kompatibilis végpontokat; szüksége lehet egy OpenAI-kompatibilis burkolóra vagy forkra.

---

## 🖥 IDE / GUI ágensek

### Cline · Roo Code · Kilo Code · Cursor

Válassza az **OpenAI Compatible** (vagy **Custom OpenAI**) szolgáltatót, és illessze be:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Mindig az **OpenAI Compatible foglalatot** használja — a dedikált OpenRouter-bejegyzés hardkódolva az openrouter.ai címre mutat, és meghiúsul. A **Cursor** megköveteli a `/v1`-et az alap-URL-ben, és egy nem üres kulcsmezőt. A **Kilo Code** esetében ismert hiba (#681), hogy az egyéni alap-URL nem kerül átadásra a modelllistázásnak — a modellazonosítót adja meg kézzel.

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

A `model: AUTODETECT` beállítással a Continue automatikusan letölti a modelllistát.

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

A mezőnevek a Zed verziójától függően változhatnak — ellenőrizze a Zed dokumentációját.

---

## 📦 SDK-k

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
    base_url="https://router.pleum.ai",   # root, /v1 nélkül — az SDK hozzáfűzi a /v1/messages részt
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # bármely PleumRouter-modell működik
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodális — kép · hang · videó

Minden modalitás OpenAI-kompatibilis HTTP-végpont ugyanazon a kulcson. Válasszon olyan modellt, amely támogatja a modalitást, a [`GET /v1/models`](https://pleum.ai/models) listából.

```bash
# Képgenerálás
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Szövegből beszéd (hangbájtokat ad vissza; a költség az X-Cost-Krw fejlécben)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Beszédből szöveg (multipart feltöltés)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Videógenerálás aszinkron: a POST egy job_id-t ad vissza, majd a GET /v1/jobs/{job_id} lekérdezésével pollingol
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API-felszín

| Végpont | Protokoll |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streamelés, eszközök, látás) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Képgenerálás |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Aszinkron videó |
| `GET /v1/models` | Modellkatalógus (nyilvános) |
| `GET /v1/credits` | Egyenleg |

---

## 🔌 További ágensek

A legtöbb, itt nem szereplő ágens ugyanígy működik — állítsa be az OpenAI-kompatibilis alap-URL-t:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** és továbbiak.

Az Anthropic-kompatibilis `/v1/messages`-en keresztül: a **claude-code-router** is csatlakozik az `ANTHROPIC_BASE_URL` segítségével.

**Modellazonosítók**: a `GET /v1/models` végponton vagy a [modellek oldalán](https://pleum.ai/models) találja meg. A Cline, Continue, OpenCode és mások automatikusan letöltik a listát. Az OpenRouter-formátumú azonosítók (`openai/gpt-4.1`) automatikusan átalakításra kerülnek.

**LiteLLM proxy** (az Aider, OpenHands, Open Interpreter, SWE-agent és a gptme LiteLLM-alapúak, és közvetlenül csatlakoznak — de ha megtartja a LiteLLM proxyt):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ előtag → OpenAI-kompatibilis útvonal
      api_base: https://router.pleum.ai/v1           # NE fűzze hozzá a /chat/completions részt
      api_key: os.environ/PLEUM_API_KEY
```

---

## Közreműködés

Sikerült a PleumRoutert egy itt nem listázott eszközzel működésre bírnia? PR-okat szívesen fogadunk — adjon hozzá egy szakaszt egy **tesztelt** konfigurációs kódrészlettel (alap-URL, kulcs környezeti változója, modellazonosító-formátum és minden buktató).

## Licenc

[MIT](LICENSE)
