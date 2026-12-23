<div align="center">

# Jinsi ya kutumia PleumRouter

**Ufunguo mmoja wa API kwa model 350+ za AI — inaoana na OpenAI, inalipiwa kwa KRW.**

[Tovuti](https://router.pleum.ai) · [Nyaraka](https://router.pleum.ai/docs) · [Model](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁体中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter ni lango la AI lililojengwa kwa soko la Korea: ufunguo mmoja (`plm_…`), base URL moja, model 350+ — GPT, Claude, Gemini, DeepSeek, Qwen, Solar na zaidi. Huongea **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages**, na **Google Gemini**, hivyo karibu kila wakala wa kuandika programu, programu-jalizi ya IDE, na SDK huunganishwa kwa mabadiliko madogo ya config. Maandishi, embeddings, picha, sauti, muziki, video na 3D zote zinapitia kwenye ufunguo ule ule.

**Kwa nini PleumRouter?** Badala ya kushughulikia kadi za mkopo za kigeni na ankara za USD kwa kila mtoa huduma, unajaza **kredi ya KRW mara moja** na kila model inachukua kutoka kwa salio lile lile. Hakuna nyongeza juu ya bei za model wala ada ya kila mwezi; ada ya jukwaa hutozwa unapoongeza pesa. Ankara za kodi za Korea (세금계산서) hutolewa kwa ombi baada ya uthibitishaji wa biashara, na ufichaji wa PII unaweza kuwashwa kwa kila ufunguo wa API.

Hifadhi hii inakusanya mapishi ya uunganishaji yanayofuata [cookbook rasmi](https://router.pleum.ai/docs/cookbook). Ilikaguliwa mara ya mwisho dhidi ya nyaraka na katalogi hai ya model: 2026-12-22.

> ⚠️ Seva ya API ni `apirouter.pleum.ai`. Ikiwa uliweka zana kwa base URL ya zamani `router.pleum.ai/v1`, ibadilishe.

## Kuanza

1. [Jiandikishe](https://router.pleum.ai/signup) → Dashibodi → **API Keys** → toa ufunguo (unaanza na `plm_`).
2. Elekeza zana yako kwenye base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Baadhi ya zana husoma OPENAI_BASE_URL badala yake — thamani ile ile, weka zote mbili.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Jaribio la moshi:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Ada za sasa na bonasi za kujiandikisha ziko kwenye [ukurasa wa bei](https://router.pleum.ai/docs/pricing).

## Uunganishaji

| Kategoria | Zana |
|---|---|
| [⚡ Kizindua amri-moja](#cli) | `pleum` CLI |
| [🤖 Wakala wa kuandika programu wa kituo](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Wakala wa IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 Vifurushi vya SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API ya midia-anuwai](#multimodal) | Picha, TTS, STT, Video, Embeddings |
| [🔌 Mambo mengine](#more) | OpenRouter-style IDs, LiteLLM proxy, wakala 15+ zaidi |

---

## <a id="cli"></a>⚡ pleum CLI — the fast path

CLI rasmi huzindua wakala unayempenda tayari ameunganishwa na PleumRouter.

```bash
npm install -g pleumrouter        # or: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # kuingia kupitia kivinjari (SSH/CI: pleum login --device)
pleum claude                      # pia: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # soga ya kituo REPL
pleum models                      # list all models with pricing
```

Inakiliwa kwa uzinduzi-otomatiki: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` hutumia mipangilio yake kwa uendeshaji huo tu. Isipokuwa pekee ni Antigravity (`agy`): `settings.json` yake hubadilishwa wakati wa uendeshaji na kurejeshwa unapotoka.

---

## <a id="terminal"></a>🤖 Terminal / CLI agents

### Claude Code (inoana na Anthropic)

Claude Code na zana za Claude Agent SDK huunganishwa kupitia kituo cha `/v1/messages` kinachofananana na Anthropic.

```bash
# ANTHROPIC_BASE_URL is the ROOT (no /v1) — the CLI appends /v1/messages itself.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # lazima iwe tupu waziwazi

claude --model claude-sonnet-5
```

Ikiwa ulikuwa umeingia kwenye Claude Code hapo awali, endesha `/logout` mara moja, iwashe upya, na uangalie base URL kwa `/status`.

> ⚠️ Usiweke `/v1` kwenye `ANTHROPIC_BASE_URL` — inakuwa `/v1/v1/messages` na kushindikana. Wito wa zana na uchipukizi hufanya kazi kuanzia mwisho hadi mwisho, hata inapoongozwa kwa model inayofanana na OpenAI.

### Codex CLI (Responses API)

Codex huunganishwa kupitia OpenAI Responses API (`/v1/responses`); njia ya Chat Completions ilitolewa kwenye Codex mnamo Februari 2026.

```toml
# ~/.codex/config.toml
# model / model_provider are document-root keys (must be above the [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex appends /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex supports only the Responses API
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
// opencode.json   (or: /connect → Other)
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

# Goose pekee
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefix the model id with openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Zote mbili hutumia muundo asilia wa Google wa `/v1beta`, kwa hivyo base URL ni mzizi bila `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity hupuuza ufunguo isipokuwa `~/.gemini/antigravity-cli/settings.json` iwe na `"modelProvider": "gemini"`. `pleum agy` hukushughulikia hili.

---

## <a id="ide"></a>🖥 IDE / GUI agents

### Cline · Roo Code · Kilo Code · Cursor

Chagua **OpenAI Compatible** (au **Custom OpenAI**) kama mtoa huduma na ubandike:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Daima tumia **nafasi ya OpenAI Compatible** — ingizo maalum la OpenRouter limeandikwa-kazi kwa openrouter.ai na litashindikana. **Cursor** inahitaji `/v1` kwenye base URL na uga wa ufunguo usio mtupu. **Kilo Code**: ikiwa orodha ya model itabaki tupu, weka kitambulisho cha model kwa mikono.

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

Ukiwa na `model: AUTODETECT` Continue huvuta orodha ya model kiotomatiki.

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

Majina ya uga yanaweza kutofautiana kulingana na toleo la Zed — angalia nyaraka za Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: endesha `pleum wire codex`. Huandika ufunguo mahususi na mtoa huduma wa PleumRouter kwenye `~/.codex/config.toml`, kisha matumizi ya Codex hutozwa kwenye kredi yako ya PleumRouter hadi uendeshe `pleum unwire codex`.

**Claude Desktop**: washa Developer Mode (Help → Troubleshooting → Enable Developer Mode), fungua Developer → Configure Third-Party Inference, kisha uweke:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Miongozo kamili: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

---

## <a id="sdks"></a>📦 SDKs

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
    base_url="https://apirouter.pleum.ai",   # mzizi, bila /v1 — SDK huongeza /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodal — image · audio · video

Endpoint hizi hutumia ufunguo ule ule. Njia zinafuata OpenAI pale ambapo inayolingana ipo, lakini vigezo vinavyokubaliwa hutegemea model — tazama [marejeleo ya API](https://router.pleum.ai/docs/api). Ili kupata model nyingine za kila aina, tumia [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Image generation
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Text-to-speech (returns audio bytes; cost in X-Cost-Krw header)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Speech-to-text (multipart upload)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Video generation is async: POST returns a job_id, then poll GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API surface

| Endpoint | Protocol |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Uzalishaji wa picha · uhariri |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Muziki wa async |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Async video |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D ya async |
| `GET /v1/models` | Model catalog (public) |
| `GET /v1/credits` | Balance |

---

## <a id="more"></a>🔌 More agents

Wengi wa wakala wasioorodheshwa hapa hufanya kazi kwa njia ile ile — weka base URL inayofanana na OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** na zaidi.

Kupitia `/v1/messages` inayofanana na Anthropic: **claude-code-router** pia huunganishwa kwa `ANTHROPIC_BASE_URL`.

**Model IDs**: zipate kwenye `GET /v1/models` au kwenye [ukurasa wa model](https://router.pleum.ai/models). Continue huvuta orodha kiotomatiki; OpenCode na zingine kadhaa zinahitaji model ziandikwe kwenye faili lao la config. Vitambulisho vya muundo-wa-OpenRouter (`openai/gpt-5.5`) hubadilishwa kiotomatiki.

**LiteLLM proxy** (Aider, OpenHands, Open Interpreter, SWE-agent na gptme vimelingana na LiteLLM na huunganishwa moja kwa moja — lakini ukihifadhi proksi ya LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ prefix → OpenAI-compat route
      api_base: https://apirouter.pleum.ai/v1        # USIONGEZE /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contributing

Umeifanya PleumRouter ifanye kazi na zana isiyoorodheshwa hapa? PRs zinakaribishwa — ongeza sehemu na kipande cha config **kilichojaribiwa** (base URL, env ya ufunguo, muundo wa kitambulisho cha model, na changamoto zozote).

## License

[MIT](LICENSE)
