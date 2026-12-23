<div align="center">

# Comment utiliser PleumRouter

**Une seule clé API pour 350+ modèles d'IA — compatible OpenAI, facturé en KRW.**

[Site](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modèles](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter est une passerelle d'IA conçue pour le marché coréen : une seule clé (`plm_…`), une seule URL de base, 350+ modèles — GPT, Claude, Gemini, DeepSeek, Qwen, Solar et plus. Elle parle **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** et **Google Gemini**, donc presque tous les agents de code, plugins d'IDE et SDK se connectent avec un petit changement de configuration. Texte, embeddings, image, parole, musique, vidéo et 3D passent tous par la même clé.

**Pourquoi PleumRouter ?** Au lieu de jongler avec des cartes de crédit étrangères et des factures en USD par fournisseur, vous rechargez **une fois du crédit en KRW** et chaque modèle prélève sur le même solde. Aucune majoration sur les prix des modèles et aucun abonnement mensuel ; des frais de plateforme s'appliquent lors du rechargement. Les factures fiscales coréennes (세금계산서) sont émises sur demande après vérification de l'entreprise, et le masquage des données personnelles (PII) peut être activé pour chaque clé API.

Ce dépôt rassemble des recettes d'intégration qui suivent le [cookbook officiel](https://router.pleum.ai/docs/cookbook). Dernière vérification par rapport à la documentation et au catalogue de modèles en production : 2026-12-22.

> ⚠️ L'hôte de l'API est `apirouter.pleum.ai`. Si vous avez configuré un outil avec l'ancienne URL de base `router.pleum.ai/v1`, modifiez-la.

## Pour démarrer

1. [Inscrivez-vous](https://router.pleum.ai/signup) → Tableau de bord → **API Keys** → émettez une clé (commence par `plm_`).
2. Pointez votre outil vers l'URL de base :

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Certains outils lisent OPENAI_BASE_URL à la place — même valeur, définissez les deux.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Test de fumée :

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

Les frais actuels et les bonus d'inscription figurent sur la [page des tarifs](https://router.pleum.ai/docs/pricing).

## Intégrations

| Catégorie | Outils |
|---|---|
| [⚡ Lanceur en une commande](#cli) | `pleum` CLI |
| [🤖 Agents de code en terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agents IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodale](#multimodal) | Images, TTS, STT, Vidéo, Embeddings |
| [🔌 Tout le reste](#more) | IDs façon OpenRouter, proxy LiteLLM, plus de 15 agents |

---

## <a id="cli"></a>⚡ pleum CLI — le chemin le plus rapide

La CLI officielle lance votre agent favori déjà configuré pour PleumRouter.

```bash
npm install -g pleumrouter        # ou : curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # connexion via le navigateur (SSH/CI : pleum login --device)
pleum claude                      # aussi : pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL de chat dans le terminal
pleum models                      # liste tous les modèles avec les tarifs
```

Pris en charge pour le lancement automatique : `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` applique ses réglages à cette exécution uniquement. La seule exception est Antigravity (`agy`) : son `settings.json` est modifié pendant l'exécution et restauré à la sortie.

---

## <a id="terminal"></a>🤖 Agents de terminal / CLI

### Claude Code (compatible Anthropic)

Claude Code et les outils du Claude Agent SDK se connectent via l'endpoint compatible Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL est la RACINE (sans /v1) — la CLI ajoute elle-même /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # doit être explicitement vide

claude --model claude-sonnet-5
```

Si vous étiez déjà connecté à Claude Code, exécutez `/logout` une fois, redémarrez-le et vérifiez l'URL de base avec `/status`.

> ⚠️ Ne mettez **pas** `/v1` dans `ANTHROPIC_BASE_URL` — cela devient `/v1/v1/messages` et échoue. Les tool calls et le streaming fonctionnent de bout en bout, même lorsqu'ils sont routés vers des modèles compatibles OpenAI.

### Codex CLI (Responses API)

Codex se connecte via l'OpenAI Responses API (`/v1/responses`) ; le chemin Chat Completions a été retiré de Codex en février 2026.

```toml
# ~/.codex/config.toml
# model / model_provider sont des clés racine du document (doivent être au-dessus de la [table]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex ajoute /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex ne supporte que la Responses API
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
// opencode.json   (ou : /connect → Other)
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

# Goose uniquement
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands : préfixez l'id du modèle par openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Les deux utilisent le format natif `/v1beta` de Google, l'URL de base est donc la racine sans `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity ignore la clé si `~/.gemini/antigravity-cli/settings.json` ne contient pas `"modelProvider": "gemini"`. `pleum agy` s'en charge pour vous.

---

## <a id="ide"></a>🖥 Agents IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Choisissez **OpenAI Compatible** (ou **Custom OpenAI**) comme fournisseur et collez :

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Utilisez toujours l'**emplacement OpenAI Compatible** — l'entrée OpenRouter dédiée est codée en dur vers openrouter.ai et échouera. **Cursor** exige `/v1` dans l'URL de base et un champ de clé non vide. **Kilo Code** : si la liste des modèles reste vide, saisissez l'ID du modèle manuellement.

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

Avec `model: AUTODETECT` Continue récupère automatiquement la liste des modèles.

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

Les noms des champs peuvent varier selon la version de Zed — consultez la documentation de Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop** : exécutez `pleum wire codex`. Cela écrit une clé dédiée et le fournisseur PleumRouter dans `~/.codex/config.toml`, et l'utilisation de Codex est alors débitée de votre crédit PleumRouter jusqu'à ce que vous exécutiez `pleum unwire codex`.

**Claude Desktop** : activez Developer Mode (Help → Troubleshooting → Enable Developer Mode), ouvrez Developer → Configure Third-Party Inference, puis saisissez :

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Guides complets : [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # racine, sans /v1 — le SDK ajoute /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodal — image · audio · vidéo

Ces endpoints utilisent la même clé. Les chemins suivent ceux d'OpenAI lorsqu'ils existent, mais les paramètres acceptés dépendent du modèle — consultez la [référence de l'API](https://router.pleum.ai/docs/api). Pour trouver d'autres modèles pour chaque modalité, utilisez [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Génération d'images
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Texte vers parole (renvoie des octets audio ; coût dans l'en-tête X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Parole vers texte (upload multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# La génération vidéo est asynchrone : POST renvoie un job_id, puis sondez GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Surface de l'API

| Endpoint | Protocole |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Génération · édition d'images |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Musique asynchrone |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Vidéo asynchrone |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D asynchrone |
| `GET /v1/models` | Catalogue de modèles (public) |
| `GET /v1/credits` | Solde |

---

## <a id="more"></a>🔌 Plus d'agents

La plupart des agents non listés ici fonctionnent pareil — définissez l'URL de base compatible OpenAI :

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** et plus.

Via `/v1/messages` compatible Anthropic : **claude-code-router** se connecte aussi avec `ANTHROPIC_BASE_URL`.

**IDs de modèles** : trouvez-les via `GET /v1/models` ou sur la [page des modèles](https://router.pleum.ai/models). Continue récupère la liste automatiquement ; OpenCode et quelques autres ont besoin que les modèles soient inscrits dans leur fichier de configuration. Les IDs au format OpenRouter (`openai/gpt-5.5`) sont convertis automatiquement.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent et gptme sont basés sur LiteLLM et se connectent directement — mais si vous gardez un proxy LiteLLM) :

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # préfixe openai/ → route OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # N'ajoutez PAS /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuer

Vous avez fait fonctionner PleumRouter avec un outil non listé ici ? Les PR sont les bienvenues — ajoutez une section avec un extrait de config **testé** (URL de base, variable d'env de clé, format d'ID de modèle et tout piège éventuel).

## Licence

[MIT](LICENSE)
