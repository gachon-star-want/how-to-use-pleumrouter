<div align="center">

# How to use PleumRouter

**מפתח API אחד למעלה מ־480 מודלי בינה מלאכותית — תואם OpenAI, מחויב בוון קוריאני (KRW).**

[אתר](https://pleum.ai) · [תיעוד](https://pleum.ai/docs) · [מודלים](https://pleum.ai/models) · [מגרש משחקים](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter הוא שער בינה מלאכותית שנבנה לשוק הקוריאני: מפתח אחד (`plm_…`), כתובת בסיס אחת, ומעל 480 מודלים מ־65 ספקים — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE ועוד. הוא דובר **OpenAI Chat Completions**, **Anthropic Messages** ו־**OpenAI Responses**, כך שכמעט כל סוכן קידוד, תוסף IDE ו־SDK מתחברים בשינוי תצורה בת שורה אחת. טקסט, embeddings, תמונה, דיבור ווידאו — כולם עוברים דרך אותו מפתח.

**למה PleumRouter?** במקום להתעסק עם כרטיסי אשראי זרים וחשבוניות בדולרים לכל ספק בנפרד, מטעינים **קרדיט בוון קוריאני (KRW) פעם אחת** וכל מודל — OpenAI, Anthropic, Google ו־62 אחרים — שואב מאותו יתרה, כאשר חשבונית מס קוריאנית (세금계산서 / חשבונית מס ערך מוסף קוריאנית) זמינה. בהרשמה מקבלים **קרדיט חינם של ₩1,000**; הטעינה הראשונה פותחת **בונוס של ₩5,000**. עמידה בחוק הפרטיות הקוריאני PIPA (חוק הגנת המידע האישי בקוריאה) מובנית.

המאגר הזה אוסף **מתכוני אינטגרציה מאומתים**. כל קטע קוד למטה נבדק מול השער החי.

## איך מתחילים

1. [נרשמים](https://pleum.ai/signup) → לוח בקרה → **API Keys** → מנפיקים מפתח (מתחיל ב־`plm_`).
2. מכוונים את הכלי לכתובת הבסיס:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# סוכנים מסוימים (OpenCode, Crush) קוראים את PLEUM_API_KEY — אותו מפתח, כדאי להגדיר את שניהם.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. בדיקת עשן:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

בהרשמה מקבלים קרדיט חינם של ₩1,000, ובטעינה הראשונה בונוס של ₩5,000.

## אינטגרציות

| קטגוריה | כלים |
|---|---|
| [⚡ משגר פקודה אחת](#-pleum-cli--הנתיב-המהיר) | `pleum` CLI |
| [🤖 סוכני קידוד בטרמינל](#-סוכני-טרמינל--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 סוכני IDE / GUI](#-סוכני-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API מולטימודלי](#-מולטימודלי--תמונה--שמע--וידאו) | Images, TTS, STT, Video, Embeddings |
| [🔌 כל השאר](#-עוד-סוכנים) | מזהים בסגנון OpenRouter, פרוקסי LiteLLM, יותר מ־15 סוכנים נוספים |

---

## ⚡ pleum CLI — הנתיב המהיר

ה־CLI הרשמי משגר את הסוכן המועדף עליך כשהוא כבר מחובר ל־PleumRouter. אף קובץ תצורה לא נוגע.

```bash
npm install -g pleumrouter        # או: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # התחברות בדפדפן, המפתח מונפק ונשמר אוטומטית
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL צ'אט בטרמינל
pleum models                      # רשימת כל המודלים עם מחירים
```

הפעלה אוטומטית נתמכת עבור: `claude` · `aider` · `codex` · `goose` · `openhands` (ובנוסף קטעי תצורה ל־`opencode` · `crush`). תצורות הכלים הקיימות שלך לעולם לא משתנות.

---

## 🤖 סוכני טרמינל / CLI

### Claude Code (תואם Anthropic)

Claude Code וכלי Claude Agent SDK מתחברים דרך נקודת הקצה תואמת ה־Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL הוא השורש (בלי /v1) — ה־CLI עצמו מוסיף את /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# ה־CLI הרשמי מעדיף ANTHROPIC_API_KEY; ליתר ביטחון כדאי להגדיר את שניהם.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **אל** תשימו `/v1` ב־`ANTHROPIC_BASE_URL` — הוא הופך ל־`/v1/v1/messages` ונכשל. קריאות כלים וסטרימינג עובדים מקצה לקצה, גם בניתוב למודלים תואמי OpenAI.

### Codex CLI (Responses API)

Codex מתחבר דרך OpenAI Responses API (`/v1/responses`); נתיב ה־Chat Completions הוסר מ־Codex בפברואר 2026.

```toml
# ~/.codex/config.toml
# model ו־model_provider הם מפתחות בשורש המסמך (חייבים להיות מעל [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex מוסיף /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex תומך רק ב־Responses API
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
// opencode.json   (או: /connect → Other)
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

# Goose / OpenHands: הוסיפו את הקידומת openai/ לפני מזהה המודל
#   model = openai/gpt-4.1
```

### Gemini CLI

ל־Gemex CLI הרשמי תמיכה חלשה בנקודות קצה חיצוניות תואמות OpenAI; ייתכן שתזדקקו ל־wrapper תואם OpenAI או לפיצול (fork).

---

## 🖥 סוכני IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

בוחרים ב־**OpenAI Compatible** (או **Custom OpenAI**) כספק ומדביקים:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ תמיד השתמשו ב־**חריץ OpenAI Compatible** — השורה הייעודית של OpenRouter מוקשחת ל־openrouter.ai ותיכשל. **Cursor** דורש `/v1` בכתובת הבסיס ושדה מפתח לא ריק. ול־**Kilo Code** יש בעיה מוכרת (#681) שבה כתובת הבסיס המותאמת אינה מועברת לרשימת המודלים — יש להזין את מזהה המודל ידנית.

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

עם `model: AUTODETECT` Continue מושך את רשימת המודלים אוטומטית.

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

שמות השדות עשויים להשתנות בין גרסאות Zed — כדאי לבדוק בתיעוד של Zed.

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
    base_url="https://router.pleum.ai",   # שורש, בלי /v1 — ה־SDK מוסיף את /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # כל מודל של PleumRouter יעבוד
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 מולטימודלי — תמונה · שמע · וידאו

כל המודליוּת הן נקודות קצה HTTP תואמות OpenAI תחת אותו מפתח. בוחרים מודל שתומך במודליות מתוך [`GET /v1/models`](https://pleum.ai/models).

```bash
# יצירת תמונה
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# טקסט־לדיבור (מחזיר בתים של שמע; העלות בכותרת X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# דיבור־לטקסט (העלאה מרובת־חלקים)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# יצירת וידאו היא אסינכרונית: POST מחזיר job_id, ואז סוקרים GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### שטח ה־API

| נקודת קצה | פרוטוקול |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (סטרימינג, כלים, ראייה) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | יצירת תמונה |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | וידאו אסינכרוני |
| `GET /v1/models` | קטלוג מודלים (ציבורי) |
| `GET /v1/credits` | יתרה |

---

## 🔌 עוד סוכנים

רוב הסוכנים שלא מופיעים כאן עובדים אותו דבר — מגדירים את כתובת הבסיס תואמת ה־OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** ועוד.

דרך `/v1/messages` תואם Anthropic: גם **claude-code-router** מתחבר עם `ANTHROPIC_BASE_URL`.

**מזהי מודלים**: מוצאים אותם ב־`GET /v1/models` או ב[דף המודלים](https://pleum.ai/models). Cline, Continue, OpenCode ואחרים מושכים את הרשימה אוטומטית. מזהים בפורמט OpenRouter (`openai/gpt-4.1`) מומרים אוטומטית.

**פרוקסי LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent ו־gptme מבוססי LiteLLM ומתחברים ישירות — אבל אם מחזיקים פרוקסי LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # קידומת openai/ → נתיב תואם OpenAI
      api_base: https://router.pleum.ai/v1           # אל תוסיפו /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## תרומה

הצלחתם להריץ את PleumRouter עם כלי שלא מופיע כאן? נשמח ל־PRs — הוסיפו סעיף עם קטע תצורה **שנבדק** (כתובת בסיס, משתנה מפתח, פורמט מזהה מודל וכל מלכודות).

## רישיון

[MIT](LICENSE)
