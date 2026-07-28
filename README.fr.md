<div align="center">

# Comment utiliser PleumRouter

**Une seule clé API pour 480+ modèles d'IA — compatible OpenAI, facturé en KRW.**

[Site](https://pleum.ai) · [Docs](https://pleum.ai/docs) · [Modèles](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter est une passerelle d'IA conçue pour le marché coréen : une seule clé (`plm_…`), une seule URL de base, 480+ modèles issus de 65 fournisseurs — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE et plus. Elle parle **OpenAI Chat Completions**, **Anthropic Messages** et **OpenAI Responses**, donc presque tous les agents de code, plugins d'IDE et SDK se connectent en modifiant une seule ligne de configuration. Texte, embeddings, image, parole et vidéo passent tous par la même clé.

**Pourquoi PleumRouter ?** Au lieu de jongler avec des cartes de crédit étrangères et des factures en USD par fournisseur, vous rechargez **une fois du crédit en KRW** et chaque modèle — OpenAI, Anthropic, Google et 62 autres — prélève sur le même solde, avec des factures fiscales coréennes (세금계산서) disponibles. À l'inscription vous obtenez **₩1.000 de crédit gratuit** ; votre premier rechargement débloque un **bonus de ₩5.000**. La conformité à la PIPA coréenne (loi sur la protection de la vie privée de Corée) est intégrée.

Ce dépôt rassemble des **recettes d'intégration vérifiées**. Chaque extrait ci-dessous est testé contre la passerelle en production.

## Pour démarrer

1. [Inscrivez-vous](https://pleum.ai/signup) → Tableau de bord → **API Keys** → émettez une clé (commence par `plm_`).
2. Pointez votre outil vers l'URL de base :

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Certains agents (OpenCode, Crush) lisent PLEUM_API_KEY — même clé, définissez les deux.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Test de fumée :

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Vous obtenez ₩1.000 de crédit gratuit à l'inscription et un bonus de ₩5.000 au premier rechargement.

## Intégrations

| Catégorie | Outils |
|---|---|
| [⚡ Lanceur en une commande](#-pleum-cli--le-chemin-le-plus-rapide) | `pleum` CLI |
| [🤖 Agents de code en terminal](#-agents-de-terminal--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Agents IDE / GUI](#-agents-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API multimodale](#-multimodal--image--audio--vidéo) | Images, TTS, STT, Vidéo, Embeddings |
| [🔌 Tout le reste](#-plus-dagents) | IDs façon OpenRouter, proxy LiteLLM, plus de 15 agents |

---

## ⚡ pleum CLI — le chemin le plus rapide

La CLI officielle lance votre agent favori déjà configuré pour PleumRouter. Aucun fichier de config touché.

```bash
npm install -g pleumrouter        # ou : curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # connexion navigateur, clé émise et enregistrée auto
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL de chat en terminal
pleum models                      # liste tous les modèles avec les tarifs
```

Supportés pour le lancement auto : `claude` · `aider` · `codex` · `goose` · `openhands` (plus des snippets de config pour `opencode` · `crush`). Vos configurations existantes ne sont jamais modifiées.

---

## 🤖 Agents de terminal / CLI

### Claude Code (compatible Anthropic)

Claude Code et les outils du Claude Agent SDK se connectent via l'endpoint compatible Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL est la RACINE (sans /v1) — la CLI ajoute elle-même /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# La CLI officielle préfère ANTHROPIC_API_KEY ; définissez les deux par sécurité.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ Ne mettez **pas** `/v1` dans `ANTHROPIC_BASE_URL` — cela devient `/v1/v1/messages` et échoue. Les tool calls et le streaming fonctionnent de bout en bout, même lorsqu'ils sont routés vers des modèles compatibles OpenAI.

### Codex CLI (Responses API)

Codex se connecte via l'OpenAI Responses API (`/v1/responses`) ; le chemin Chat Completions a été retiré de Codex en février 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sont des clés racine du document (doivent être au-dessus de la [table]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex ajoute /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex ne supporte que la Responses API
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
// opencode.json   (ou : /connect → Other)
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

# Goose / OpenHands : préfixez l'id du modèle par openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

Le Gemini CLI en amont a un support limité des endpoints externes compatibles OpenAI ; vous pourriez avoir besoin d'un wrapper ou d'un fork compatible OpenAI.

---

## 🖥 Agents IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Choisissez **OpenAI Compatible** (ou **Custom OpenAI**) comme fournisseur et collez :

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Utilisez toujours le **slot OpenAI Compatible** — l'entrée dédiée OpenRouter est codée en dur vers openrouter.ai et échouera. **Cursor** exige `/v1` dans l'URL de base et un champ de clé non vide. **Kilo Code** a un problème connu (#681) où l'URL de base personnalisée n'est pas transmise au listage des modèles — saisissez l'ID du modèle manuellement.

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

Avec `model: AUTODETECT` Continue récupère automatiquement la liste des modèles.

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

Les noms des champs peuvent varier selon la version de Zed — consultez la documentation de Zed.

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
    base_url="https://router.pleum.ai",   # racine, sans /v1 — le SDK ajoute /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # n'importe quel modèle PleumRouter fonctionne
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — image · audio · vidéo

Toutes les modalités sont des endpoints HTTP compatibles OpenAI sous la même clé. Choisissez un modèle qui supporte la modalité dans [`GET /v1/models`](https://pleum.ai/models).

```bash
# Génération d'images
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Texte vers parole (renvoie des octets audio ; coût dans l'en-tête X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Parole vers texte (upload multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# La génération vidéo est asynchrone : POST renvoie un job_id, puis sondez GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Surface de l'API

| Endpoint | Protocole |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Génération d'images |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Vidéo asynchrone |
| `GET /v1/models` | Catalogue de modèles (public) |
| `GET /v1/credits` | Solde |

---

## 🔌 Plus d'agents

La plupart des agents non listés ici fonctionnent pareil — définissez l'URL de base compatible OpenAI :

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** et plus.

Via `/v1/messages` compatible Anthropic : **claude-code-router** se connecte aussi avec `ANTHROPIC_BASE_URL`.

**IDs de modèles** : trouvez-les sur `GET /v1/models` ou la [page des modèles](https://pleum.ai/models). Cline, Continue, OpenCode et d'autres récupèrent la liste automatiquement. Les IDs au format OpenRouter (`openai/gpt-4.1`) sont convertis automatiquement.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent et gptme sont basés sur LiteLLM et se connectent directement — mais si vous gardez un proxy LiteLLM) :

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # préfixe openai/ → route OpenAI-compat
      api_base: https://router.pleum.ai/v1           # NE PAS ajouter /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuer

Vous avez fait fonctionner PleumRouter avec un outil non listé ici ? Les PR sont les bienvenues — ajoutez une section avec un extrait de config **testé** (URL de base, variable d'env de clé, format d'ID de modèle et tout piège éventuel).

## Licence

[MIT](LICENSE)
