<div align="center">

# How to use PleumRouter

**מפתח API אחד למעלה מ־350 מודלי בינה מלאכותית — תואם OpenAI, מחויב בוון קוריאני (KRW).**

[אתר](https://router.pleum.ai) · [תיעוד](https://router.pleum.ai/docs) · [מודלים](https://router.pleum.ai/models) · [מגרש משחקים](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter הוא שער בינה מלאכותית שנבנה לשוק הקוריאני: מפתח אחד (`plm_…`), כתובת בסיס אחת, ומעל 350 מודלים — GPT, Claude, Gemini, DeepSeek, Qwen, Solar ועוד. הוא דובר **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** ו־**Google Gemini**, כך שכמעט כל סוכן קידוד, תוסף IDE ו־SDK מתחברים בשינוי תצורה קטן. טקסט, embeddings, תמונה, דיבור, מוזיקה, וידאו ותלת־ממד עוברים כולם דרך אותו מפתח.

**למה PleumRouter?** במקום להתעסק עם כרטיסי אשראי זרים וחשבוניות בדולרים לכל ספק בנפרד, מטעינים **קרדיט בוון קוריאני (KRW) פעם אחת** וכל מודל שואב מאותה יתרה. אין תוספת על מחירי המודלים ואין דמי מנוי חודשיים; בעת טעינה חלה עמלת פלטפורמה. חשבוניות מס קוריאניות (세금계산서) מונפקות לפי בקשה לאחר אימות העסק, ואפשר להפעיל מיסוך PII לכל מפתח API.

המאגר הזה אוסף מתכוני אינטגרציה בהתאם ל[ספר המתכונים הרשמי](https://router.pleum.ai/docs/cookbook). בדיקה אחרונה מול התיעוד וקטלוג המודלים החי: 2026-12-22.

> ⚠️ מארח ה־API הוא `apirouter.pleum.ai`. אם הגדרתם כלי עם כתובת הבסיס הישנה `router.pleum.ai/v1`, שנו אותה.

## איך מתחילים

1. [נרשמים](https://router.pleum.ai/signup) → לוח בקרה → **API Keys** → מנפיקים מפתח (מתחיל ב־`plm_`).
2. מכוונים את הכלי לכתובת הבסיס:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# חלק מהכלים קוראים במקום זאת את OPENAI_BASE_URL — אותו ערך, כדאי להגדיר את שניהם.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. בדיקת עשן:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

העמלות הנוכחיות ובונוסי ההרשמה מופיעים ב[דף התמחור](https://router.pleum.ai/docs/pricing).

## אינטגרציות

| קטגוריה | כלים |
|---|---|
| [⚡ משגר פקודה אחת](#cli) | `pleum` CLI |
| [🤖 סוכני קידוד בטרמינל](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 סוכני IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 ערכות SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API רב־אופני](#multimodal) | Images, TTS, STT, Video, Embeddings |
| [🔌 כל השאר](#more) | מזהים בסגנון OpenRouter, פרוקסי LiteLLM, יותר מ־15 סוכנים נוספים |

---

## <a id="cli"></a>⚡ pleum CLI — הנתיב המהיר

ה־CLI הרשמי משגר את הסוכן המועדף עליך כשהוא כבר מחובר ל־PleumRouter.

```bash
npm install -g pleumrouter        # או: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # התחברות בדפדפן (SSH/CI: pleum login --device)
pleum claude                      # גם: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL צ'אט בטרמינל
pleum models                      # רשימת כל המודלים עם מחירים
```

הפעלה אוטומטית נתמכת עבור: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` מחיל את ההגדרות שלו על אותה הרצה בלבד. החריג היחיד הוא Antigravity (`agy`): קובץ `settings.json` שלו משתנה במהלך ההרצה ומשוחזר ביציאה.

---

## <a id="terminal"></a>🤖 סוכני טרמינל / CLI

### Claude Code (תואם Anthropic)

Claude Code וכלי Claude Agent SDK מתחברים דרך נקודת הקצה תואמת ה־Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL הוא השורש (בלי /v1) — ה־CLI עצמו מוסיף את /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # חייב להיות ריק במפורש

claude --model claude-sonnet-5
```

אם התחברתם בעבר ל־Claude Code, הריצו `/logout` פעם אחת, הפעילו אותו מחדש ובדקו את כתובת הבסיס עם `/status`.

> ⚠️ **אל** תשימו `/v1` ב־`ANTHROPIC_BASE_URL` — הוא הופך ל־`/v1/v1/messages` ונכשל. קריאות כלים וסטרימינג עובדים מקצה לקצה, גם בניתוב למודלים תואמי OpenAI.

### Codex CLI (Responses API)

Codex מתחבר דרך OpenAI Responses API (`/v1/responses`); נתיב ה־Chat Completions הוסר מ־Codex בפברואר 2026.

```toml
# ~/.codex/config.toml
# model ו־model_provider הם מפתחות בשורש המסמך (חייבים להיות מעל [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex מוסיף /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex תומך רק ב־Responses API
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
// opencode.json   (או: /connect → Other)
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

# רק ל־Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: הוסיפו את הקידומת openai/ לפני מזהה המודל
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

שניהם משתמשים בפורמט `/v1beta` המקורי של Google, ולכן כתובת הבסיס היא השורש ללא `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity מתעלם מהמפתח אלא אם `~/.gemini/antigravity-cli/settings.json` מכיל `"modelProvider": "gemini"`. `pleum agy` מטפל בזה בשבילכם.

---

## <a id="ide"></a>🖥 סוכני IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

בוחרים ב־**OpenAI Compatible** (או **Custom OpenAI**) כספק ומדביקים:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ תמיד השתמשו ב־**חריץ OpenAI Compatible** — השורה הייעודית של OpenRouter מוקשחת ל־openrouter.ai ותיכשל. **Cursor** דורש `/v1` בכתובת הבסיס ושדה מפתח לא ריק. **Kilo Code**: אם רשימת המודלים נשארת ריקה, יש להזין את מזהה המודל ידנית.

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

עם `model: AUTODETECT` Continue מושך את רשימת המודלים אוטומטית.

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

שמות השדות עשויים להשתנות בין גרסאות Zed — כדאי לבדוק בתיעוד של Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: הריצו `pleum wire codex`. הפקודה כותבת מפתח ייעודי ואת ספק PleumRouter לתוך `~/.codex/config.toml`, ומאז השימוש ב־Codex מחויב מקרדיט PleumRouter שלכם עד שתריצו `pleum unwire codex`.

**Claude Desktop**: הפעילו את מצב המפתחים (Help → Troubleshooting → Enable Developer Mode), פתחו את Developer → Configure Third-Party Inference והזינו:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

מדריכים מלאים: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # שורש, בלי /v1 — ה־SDK מוסיף את /v1/messages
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

## <a id="multimodal"></a>🎨 מולטימודלי — תמונה · שמע · וידאו

נקודות הקצה האלה משתמשות באותו מפתח. הנתיבים תואמים את OpenAI היכן שקיים מקביל, אבל הפרמטרים המתקבלים תלויים במודל — ראו את [תיעוד ה־API](https://router.pleum.ai/docs/api). כדי למצוא מודלים נוספים לכל אופן, השתמשו ב־[`GET /v1/models`](https://router.pleum.ai/models).

```bash
# יצירת תמונה
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# טקסט־לדיבור (מחזיר בתים של שמע; העלות בכותרת X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# דיבור־לטקסט (העלאה מרובת־חלקים)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# יצירת וידאו היא אסינכרונית: POST מחזיר job_id, ואז סוקרים GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### שטח ה־API

| נקודת קצה | פרוטוקול |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (סטרימינג, כלים, ראייה) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | יצירת תמונה · עריכה |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | מוזיקה אסינכרונית |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | וידאו אסינכרוני |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | תלת־ממד אסינכרוני |
| `GET /v1/models` | קטלוג מודלים (ציבורי) |
| `GET /v1/credits` | יתרה |

---

## <a id="more"></a>🔌 עוד סוכנים

רוב הסוכנים שלא מופיעים כאן עובדים אותו דבר — מגדירים את כתובת הבסיס תואמת ה־OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ועוד.

דרך `/v1/messages` תואם Anthropic: גם **claude-code-router** מתחבר עם `ANTHROPIC_BASE_URL`.

**מזהי מודלים**: מוצאים אותם ב־`GET /v1/models` או ב[דף המודלים](https://router.pleum.ai/models). Continue מושך את הרשימה אוטומטית; ב־OpenCode ובכמה כלים אחרים צריך לכתוב את המודלים בקובץ התצורה. מזהים בפורמט OpenRouter (`openai/gpt-5.5`) מומרים אוטומטית.

**פרוקסי LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent ו־gptme מבוססי LiteLLM ומתחברים ישירות — אבל אם מחזיקים פרוקסי LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # קידומת openai/ → נתיב תואם OpenAI
      api_base: https://apirouter.pleum.ai/v1        # אל תוסיפו /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## תרומה

הצלחתם להריץ את PleumRouter עם כלי שלא מופיע כאן? נשמח ל־PRs — הוסיפו סעיף עם קטע תצורה **שנבדק** (כתובת בסיס, משתנה מפתח, פורמט מזהה מודל וכל מלכודות).

## רישיון

[MIT](LICENSE)
