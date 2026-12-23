<div align="center">

# Πώς να χρησιμοποιήσετε το PleumRouter

**Ένα κλειδί API για 350+ μοντέλα AI — συμβατό με OpenAI, με χρέωση σε KRW.**

[Ιστότοπος](https://router.pleum.ai) · [Τεκμηρίωση](https://router.pleum.ai/docs) · [Μοντέλα](https://router.pleum.ai/models) · [Περιβάλλον δοκιμών](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

Το PleumRouter είναι ένα AI gateway φτιαγμένο για την κορεατική αγορά: ένα κλειδί (`plm_…`), ένα base URL, 350+ μοντέλα — GPT, Claude, Gemini, DeepSeek, Qwen, Solar και άλλα. Μιλά **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** και **Google Gemini**, οπότε σχεδόν κάθε coding agent, πρόσθετο IDE και SDK συνδέεται με μια μικρή αλλαγή ρυθμίσεων. Κείμενο, embeddings, εικόνα, ομιλία, μουσική, βίντεο και 3D περνούν όλα από το ίδιο κλειδί.

**Γιατί PleumRouter;** Αντί να διαχειρίζεστε ξένες πιστωτικές κάρτες και τιμολόγια σε USD ανά πάροχο, φορτίζετε **πίστωση KRW μία φορά** και κάθε μοντέλο αντλεί από το ίδιο υπόλοιπο. Δεν υπάρχει προσαύξηση στις τιμές των μοντέλων ούτε μηνιαία συνδρομή· κατά τη φόρτιση εφαρμόζεται τέλος πλατφόρμας. Τα κορεατικά φορολογικά τιμολόγια (세금계산서) εκδίδονται κατόπιν αιτήματος μετά την επαλήθευση της επιχείρησης, και η απόκρυψη PII μπορεί να ενεργοποιηθεί ανά κλειδί API.

Αυτό το αποθετήριο συγκεντρώνει συνταγές ενσωμάτωσης που ακολουθούν το [επίσημο cookbook](https://router.pleum.ai/docs/cookbook). Τελευταίος έλεγχος με βάση την τεκμηρίωση και τον ζωντανό κατάλογο μοντέλων: 2026-12-22.

> ⚠️ Ο host του API είναι `apirouter.pleum.ai`. Αν έχετε ρυθμίσει κάποιο εργαλείο με το παλιό base URL `router.pleum.ai/v1`, αλλάξτε το.

## Ξεκινώντας

1. [Εγγραφείτε](https://router.pleum.ai/signup) → Πίνακας → **API Keys** → εκδώστε ένα key (ξεκινά με `plm_`).
2. Κατευθύνετε το εργαλείο σας στο base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Κάποια εργαλεία διαβάζουν αντ' αυτού το OPENAI_BASE_URL — ίδια τιμή, ορίστε και τα δύο.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Δοκιμή σύνδεσης:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Τα τρέχοντα τέλη και τα μπόνους εγγραφής βρίσκονται στη [σελίδα τιμών](https://router.pleum.ai/docs/pricing).

## Ενσωματώσεις

| Κατηγορία | Εργαλεία |
|---|---|
| [⚡ Εκκίνηση με μία εντολή](#cli) | `pleum` CLI |
| [🤖 Coding agents τερματικού](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agents IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 Πολυτροπικό API](#multimodal) | Εικόνες, TTS, STT, Βίντεο, Embeddings |
| [🔌 Όλα τα υπόλοιπα](#more) | IDs τύπου OpenRouter, proxy LiteLLM, 15+ ακόμη agents |

---

## <a id="cli"></a>⚡ pleum CLI — η γρήγορη διαδρομή

Το επίσημο CLI εκκινεί τον αγαπημένο σας agent ήδη συνδεδεμένο με το PleumRouter.

```bash
npm install -g pleumrouter        # ή: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # σύνδεση μέσω browser (SSH/CI: pleum login --device)
pleum claude                      # επίσης: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL συνομιλίας στο τερματικό
pleum models                      # λίστα όλων των μοντέλων με τιμές
```

Υποστηρίζονται για αυτόματη εκκίνηση: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

Το `pleum launch` εφαρμόζει τις ρυθμίσεις του μόνο σε εκείνη την εκτέλεση. Η μοναδική εξαίρεση είναι το Antigravity (`agy`): το `settings.json` του αλλάζει κατά την εκτέλεση και επαναφέρεται κατά την έξοδο.

---

## <a id="terminal"></a>🤖 Τερματικοί / CLI πράκτορες

### Claude Code (συμβατό με Anthropic)

Το Claude Code και τα εργαλεία Claude Agent SDK συνδέονται μέσω του συμβατού με το Anthropic endpoint `/v1/messages`.

```bash
# Το ANTHROPIC_BASE_URL είναι το ROOT (χωρίς /v1) — το CLI προσθέτει το /v1/messages μόνο του.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # πρέπει να είναι ρητά κενό

claude --model claude-sonnet-5
```

Αν είχατε ήδη συνδεθεί στο Claude Code, εκτελέστε `/logout` μία φορά, επανεκκινήστε το και ελέγξτε το base URL με `/status`.

> ⚠️ **Μην** βάζετε `/v1` στο `ANTHROPIC_BASE_URL` — γίνεται `/v1/v1/messages` και αποτυγχάνει. Τα tool calls και το streaming λειτουργούν εξ αρχής σε όλη τη διαδρομή, ακόμα και όταν δρομολογούνται σε μοντέλα συμβατά με OpenAI.

### Codex CLI (Responses API)

Το Codex συνδέεται μέσω του OpenAI Responses API (`/v1/responses`)· η διαδρομή Chat Completions αφαιρέθηκε από το Codex τον Φεβρουάριο του 2026.

```toml
# ~/.codex/config.toml
# τα model / model_provider είναι κλειδιά ρίζας του εγγράφου (πρέπει να είναι πάνω από το [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # το Codex προσθέτει /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # το Codex υποστηρίζει μόνο το Responses API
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
// opencode.json   (ή: /connect → Other)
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

# Μόνο για Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: βάλτε πρόθεμα openai/ στο id του μοντέλου
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Και τα δύο χρησιμοποιούν την εγγενή μορφή `/v1beta` της Google, οπότε το base URL είναι η ρίζα χωρίς `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Το Antigravity αγνοεί το κλειδί εκτός αν το `~/.gemini/antigravity-cli/settings.json` περιέχει `"modelProvider": "gemini"`. Το `pleum agy` το αναλαμβάνει για εσάς.

---

## <a id="ide"></a>🖥 IDE / GUI πράκτορες

### Cline · Roo Code · Kilo Code · Cursor

Επιλέξτε **OpenAI Compatible** (ή **Custom OpenAI**) ως πάροχο και επικολλήστε:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Χρησιμοποιείτε πάντα τη **θέση OpenAI Compatible** — η ειδική καταχώριση OpenRouter είναι καρφωμένη στο openrouter.ai και θα αποτύχει. Το **Cursor** απαιτεί `/v1` στο base URL και μη κενό πεδίο κλειδιού. **Kilo Code**: αν η λίστα μοντέλων παραμένει κενή, εισαγάγετε το ID του μοντέλου χειροκίνητα.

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

Με `model: AUTODETECT` το Continue αντλεί τη λίστα μοντέλων αυτόματα.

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

Τα ονόματα πεδίων μπορεί να διαφέρουν ανά έκδοση του Zed — ελέγξτε την τεκμηρίωση του Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: εκτελέστε `pleum wire codex`. Γράφει ένα ειδικό κλειδί και τον πάροχο PleumRouter στο `~/.codex/config.toml`, και η χρήση του Codex χρεώνεται τότε στην πίστωσή σας στο PleumRouter μέχρι να εκτελέσετε `pleum unwire codex`.

**Claude Desktop**: ενεργοποιήστε το Developer Mode (Help → Troubleshooting → Enable Developer Mode), ανοίξτε Developer → Configure Third-Party Inference και εισαγάγετε:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Πλήρεις οδηγοί: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # ρίζα, χωρίς /v1 — το SDK προσθέτει /v1/messages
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

## <a id="multimodal"></a>🎨 Πολυτροπικό — εικόνα · ήχος · βίντεο

Αυτά τα endpoints χρησιμοποιούν το ίδιο κλειδί. Οι διαδρομές ακολουθούν του OpenAI όπου υπάρχουν, αλλά οι αποδεκτές παράμετροι εξαρτώνται από το μοντέλο — δείτε την [αναφορά API](https://router.pleum.ai/docs/api). Για να βρείτε άλλα μοντέλα για κάθε τροπικότητα, χρησιμοποιήστε το [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Δημιουργία εικόνας
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Κείμενο-σε-ομιλία (επιστρέφει bytes ήχου· κόστος στην κεφαλίδα X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Ομιλία-σε-κείμενο (multipart μεταφόρτωση)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Η δημιουργία βίντεο είναι ασύγχρονη: το POST επιστρέφει job_id, μετά κάνετε poll το GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Επιφάνεια API

| Endpoint | Πρωτόκολλο |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Δημιουργία · επεξεργασία εικόνων |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Ασύγχρονη μουσική |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Ασύγχρονο βίντεο |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | Ασύγχρονο 3D |
| `GET /v1/models` | Κατάλογος μοντέλων (δημόσιος) |
| `GET /v1/credits` | Υπόλοιπο |

---

## <a id="more"></a>🔌 Περισσότεροι πράκτορες

Οι περισσότεροι πράκτορες που δεν αναφέρονται εδώ λειτουργούν με τον ίδιο τρόπο — ορίστε το OpenAI-συμβατό base URL:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** και άλλα.

Μέσω του Anthropic-συμβατού `/v1/messages`: το **claude-code-router** συνδέεται επίσης μέσω `ANTHROPIC_BASE_URL`.

**IDs μοντέλων**: θα τα βρείτε στο `GET /v1/models` ή στη [σελίδα μοντέλων](https://router.pleum.ai/models). Το Continue ανακτά τη λίστα αυτόματα· το OpenCode και ορισμένα άλλα χρειάζονται τα μοντέλα γραμμένα στο αρχείο ρυθμίσεών τους. Τα IDs σε μορφή OpenRouter (`openai/gpt-5.5`) μετατρέπονται αυτόματα.

**LiteLLM proxy** (τα Aider, OpenHands, Open Interpreter, SWE-agent και gptme βασίζονται στο LiteLLM και συνδέονται απευθείας — αλλά αν κρατάτε έναν LiteLLM proxy):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # το πρόθεμα openai/ → OpenAI-compat διαδρομή
      api_base: https://apirouter.pleum.ai/v1        # ΜΗΝ προσθέσετε /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Συνεισφορά

Το PleumRouter δουλεύει με κάποιο εργαλείο που δεν είναι στη λίστα; Τα PR είναι ευπρόσδεκτα — προσθέστε μια ενότητα με ένα **δοκιμασμένο** απόσπασμα ρύθμισης (base URL, env του key, μορφή ID μοντέλου και τυχόν παγίδες).

## Άδεια

[MIT](LICENSE)
