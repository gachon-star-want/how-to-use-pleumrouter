<div align="center">

# Πώς να χρησιμοποιήσετε το PleumRouter

**Ένα API key για 480+ μοντέλα AI — συμβατό με OpenAI, χρέωση σε KRW.**

[Ιστότοπος](https://pleum.ai) · [Τεκμηρίωση](https://pleum.ai/docs) · [Μοντέλα](https://pleum.ai/models) · [Περιβάλλον δοκιμών](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

Το PleumRouter είναι μια πύλη AI φτιαγμένη για την κορεατική αγορά: ένα key (`plm_…`), ένα base URL, 480+ μοντέλα από 65 παρόχους — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE και άλλα. Υποστηρίζει **OpenAI Chat Completions**, **Anthropic Messages** και **OpenAI Responses**, οπότε σχεδόν κάθε πράκτορας κώδικα, πρόσθετο IDE και SDK συνδέεται με αλλαγή μιας γραμμής ρύθμισης. Κείμενο, embeddings, εικόνα, ομιλία και βίντεο περνούν όλα από το ίδιο key.

**Γιατί PleumRouter;** Αντί να ισορροπείτε ξένες πιστωτικές κάρτες και τιμολόγια σε USD ανά πάροχο, φορτίζετε **πιστωτικό KRW μία φορά** και κάθε μοντέλο — OpenAI, Anthropic, Google και άλλα 62 — αντλεί από το ίδιο υπόλοιπο, με διαθεσιμότητα κορεατικών φορολογικών τιμολογίων (세금계산서). Με την εγγραφή παίρνετε **₩1,000 δωρεάν πιστωτικό**· η πρώτη φόρτιση ξεκλειδώνει ένα **μπόνους ₩5,000**. Η συμμόρφωση με τον κορεατικό νόμο PIPA (νόμος περί απορρήτου της Νότιας Κορέας) είναι ενσωματωμένη.

Αυτό το αποθετήριο συγκεντρώνει **επαληθευμένες συνταγές ενσωμάτωσης**. Κάθε απόσπασμα παρακάτω έχει δοκιμαστεί απέναντι στην ζωντανή πύλη.

## Ξεκινώντας

1. [Εγγραφείτε](https://pleum.ai/signup) → Πίνακας → **API Keys** → εκδώστε ένα key (ξεκινά με `plm_`).
2. Κατευθύνετε το εργαλείο σας στο base URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Μερικοί πράκτορες (OpenCode, Crush) διαβάζουν PLEUM_API_KEY — ίδιο key, ορίστε και τα δύο.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Δοκιμή σύνδεσης:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Παίρνετε ₩1,000 δωρεάν πιστωτικό στην εγγραφή και ένα μπόνους ₩5,000 στην πρώτη φόρτιση.

## Ενσωματώσεις

| Κατηγορία | Εργαλεία |
|---|---|
| [⚡ Εκκίνηση με μία εντολή](#-pleum-cli--η-γρήγορη-διαδρομή) | `pleum` CLI |
| [🤖 Τερματικοί πράκτορες κώδικα](#-τερματικοί--cli-πράκτορες) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI πράκτορες](#-ide--gui-πράκτορες) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdk) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 Πολυτροπικό API](#-πολυτροπικό--εικόνα--ήχος--βίντεο) | Εικόνες, TTS, STT, βίντεο, embeddings |
| [🔌 Όλα τα υπόλοιπα](#-περισσότεροι-πράκτορες) | IDs στυλ OpenRouter, LiteLLM proxy, 15+ ακόμα πράκτορες |

---

## ⚡ pleum CLI — η γρήγορη διαδρομή

Το επίσημο CLI εκκινεί τον αγαπημένο σας πράκτορα ήδη ρυθμισμένο στο PleumRouter. Χωρίς να πειράξετε αρχεία ρυθμίσεων.

```bash
npm install -g pleumrouter        # ή: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # σύνδεση μέσω browser, το key εκδίδεται & αποθηκεύεται αυτόματα
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # τερματικό chat REPL
pleum models                      # λίστα όλων των μοντέλων με τιμές
```

Αυτόματη εκκίνηση υποστηρίζεται για: `claude` · `aider` · `codex` · `goose` · `openhands` (συν αποσπάσματα ρυθμίσεων για `opencode` · `crush`). Οι υπάρχουσες ρυθμίσεις των εργαλείων σας δεν τροποποιούνται ποτέ.

---

## 🤖 Τερματικοί / CLI πράκτορες

### Claude Code (συμβατό με Anthropic)

Το Claude Code και τα εργαλεία Claude Agent SDK συνδέονται μέσω του συμβατού με το Anthropic endpoint `/v1/messages`.

```bash
# Το ANTHROPIC_BASE_URL είναι το ROOT (χωρίς /v1) — το CLI προσθέτει το /v1/messages μόνο του.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# Το επίσημο CLI προτιμά ANTHROPIC_API_KEY· ορίστε και τα δύο για ασφάλεια.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Μην** βάζετε `/v1` στο `ANTHROPIC_BASE_URL` — γίνεται `/v1/v1/messages` και αποτυγχάνει. Τα tool calls και το streaming λειτουργούν εξ αρχής σε όλη τη διαδρομή, ακόμα και όταν δρομολογούνται σε μοντέλα συμβατά με OpenAI.

### Codex CLI (Responses API)

Το Codex συνδέεται μέσω του OpenAI Responses API (`/v1/responses`)· η διαδρομή Chat Completions αφαιρέθηκε από το Codex τον Φεβρουάριο του 2026.

```toml
# ~/.codex/config.toml
# τα model / model_provider είναι κλειδιά ρίζας του εγγράφου (πρέπει να είναι πάνω από το [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # το Codex προσθέτει /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # το Codex υποστηρίζει μόνο το Responses API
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
// opencode.json   (ή: /connect → Other)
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

# Goose / OpenHands: βάλτε πρόθεμα openai/ στο id του μοντέλου
#   model = openai/gpt-4.1
```

### Gemini CLI

Το upstream Gemini CLI έχει ασθενή υποστήριξη για εξωτερικά OpenAI-συμβατά endpoints· μπορεί να χρειαστείτε ένα OpenAI-συμβατό wrapper ή fork.

---

## 🖥 IDE / GUI πράκτορες

### Cline · Roo Code · Kilo Code · Cursor

Επιλέξτε **OpenAI Compatible** (ή **Custom OpenAI**) ως πάροχο και επικολλήστε:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Πάντα να χρησιμοποιείτε τη θύρα **OpenAI Compatible** — η αποκλειστική εγγραφή OpenRouter είναι προγραμματισμένη στο openrouter.ai και θα αποτύχει. Το **Cursor** απαιτεί `/v1` στο base URL και ένα μη κενό πεδίο key. Το **Kilo Code** έχει ένα γνωστό θέμα (#681) όπου το προσαρμοσμένο base URL δεν περνάει στην άντληση λίστας μοντέλων — εισάγετε το Model ID χειροκίνητα.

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

Με `model: AUTODETECT` το Continue αντλεί τη λίστα μοντέλων αυτόματα.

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

Τα ονόματα πεδίων μπορεί να διαφέρουν ανά έκδοση του Zed — ελέγξτε την τεκμηρίωση του Zed.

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
    base_url="https://router.pleum.ai",   # ρίζα, χωρίς /v1 — το SDK προσθέτει /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # λειτουργεί οποιοδήποτε μοντέλο PleumRouter
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Πολυτροπικό — εικόνα · ήχος · βίντεο

Όλες οι modalities είναι OpenAI-συμβατά HTTP endpoints στο ίδιο key. Επιλέξτε ένα μοντέλο που υποστηρίζει την επιθυμητή modality από το [`GET /v1/models`](https://pleum.ai/models).

```bash
# Δημιουργία εικόνας
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Κείμενο-σε-ομιλία (επιστρέφει bytes ήχου· κόστος στην κεφαλίδα X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Ομιλία-σε-κείμενο (multipart μεταφόρτωση)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Η δημιουργία βίντεο είναι ασύγχρονη: το POST επιστρέφει job_id, μετά κάνετε poll το GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Επιφάνεια API

| Endpoint | Πρωτόκολλο |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Δημιουργία εικόνας |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Ασύγχρονο βίντεο |
| `GET /v1/models` | Κατάλογος μοντέλων (δημόσιος) |
| `GET /v1/credits` | Υπόλοιπο |

---

## 🔌 Περισσότεροι πράκτορες

Οι περισσότεροι πράκτορες που δεν αναφέρονται εδώ λειτουργούν με τον ίδιο τρόπο — ορίστε το OpenAI-συμβατό base URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** και άλλα.

Μέσω του Anthropic-συμβατού `/v1/messages`: το **claude-code-router** συνδέεται επίσης μέσω `ANTHROPIC_BASE_URL`.

**IDs μοντέλων**: βρείτε τα στο `GET /v1/models` ή στη [σελίδα μοντέλων](https://pleum.ai/models). Τα Cline, Continue, OpenHands και άλλα αντλούν τη λίστα αυτόματα. Τα IDs σε μορφή OpenRouter (`openai/gpt-4.1`) μετατρέπονται αυτόματα.

**LiteLLM proxy** (τα Aider, OpenHands, Open Interpreter, SWE-agent και gptme βασίζονται στο LiteLLM και συνδέονται απευθείας — αλλά αν κρατάτε έναν LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # το πρόθεμα openai/ → OpenAI-compat διαδρομή
      api_base: https://router.pleum.ai/v1           # ΜΗΝ προσθέσετε /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Συνεισφορά

Το PleumRouter δουλεύει με κάποιο εργαλείο που δεν είναι στη λίστα; Τα PR είναι ευπρόσδεκτα — προσθέστε μια ενότητα με ένα **δοκιμασμένο** απόσπασμα ρύθμισης (base URL, env του key, μορφή ID μοντέλου και τυχόν παγίδες).

## Άδεια

[MIT](LICENSE)
