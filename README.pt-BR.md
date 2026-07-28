<div align="center">

# Como usar o PleumRouter

**Uma única API key para 480+ modelos de IA — compatível com OpenAI, faturado em KRW.**

[Site](https://pleum.ai) · [Docs](https://pleum.ai/docs) · [Modelos](https://pleum.ai/models) · [Playground](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

O PleumRouter é um gateway de IA construído para o mercado coreano: uma chave (`plm_…`), uma base URL, 480+ modelos de 65 provedores — GPT, Claude, Gemini, DeepSeek, Qwen, EXAONE e mais. Ele fala **OpenAI Chat Completions**, **Anthropic Messages** e **OpenAI Responses**, então quase todo agente de código, plugin de IDE e SDK se conecta mudando uma linha de config. Texto, embeddings, imagem, fala e vídeo passam todos pela mesma chave.

**Por que o PleumRouter?** Em vez de quebrar a cabeça com cartões de crédito estrangeiros e faturas em USD por provedor, você recarrega **crédito em KRW uma vez** e cada modelo — OpenAI, Anthropic, Google e outros 62 — desconta do mesmo saldo, com notas fiscais coreanas (세금계산서) disponíveis. Ao se cadastrar você ganha **₩1.000 de crédito grátis**; sua primeira recarga desbloqueia um **bônus de ₩5.000**. Conformidade com a PIPA coreana (lei de privacidade da Coreia) já está embutida.

Este repo reúne **receitas de integração verificadas**. Cada snippet abaixo foi testado contra o gateway em produção.

## Começando

1. [Cadastre-se](https://pleum.ai/signup) → Dashboard → **API Keys** → emita uma chave (começa com `plm_`).
2. Aponte sua ferramenta para a base URL:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# Alguns agentes (OpenCode, Crush) leem PLEUM_API_KEY — mesma chave, defina ambos.
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. Teste de fumaça:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

Você ganha ₩1.000 de crédito grátis no cadastro e um bônus de ₩5.000 na primeira recarga.

## Integrações

| Categoria | Ferramentas |
|---|---|
| [⚡ Lançador de um comando](#-pleum-cli--o-caminho-rápido) | `pleum` CLI |
| [🤖 Agentes de código no terminal](#-agentes-de-terminal--cli) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 Agentes IDE / GUI](#-agentes-ide--gui) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDKs](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 API multimodal](#-multimodal--imagem--audio--vídeo) | Imagens, TTS, STT, Vídeo, Embeddings |
| [🔌 Todo o resto](#-mais-agentes) | IDs estilo OpenRouter, proxy LiteLLM, mais de 15 agentes |

---

## ⚡ pleum CLI — o caminho rápido

A CLI oficial já lança seu agente favorito conectado ao PleumRouter. Sem tocar em arquivos de config.

```bash
npm install -g pleumrouter        # ou: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # login no navegador, chave emitida e salva automaticamente
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # REPL de chat no terminal
pleum models                      # lista todos os modelos com preços
```

Com suporte a auto-launch: `claude` · `aider` · `codex` · `goose` · `openhands` (além de snippets de config para `opencode` · `crush`). Seus arquivos de config existentes nunca são modificados.

---

## 🤖 Agentes de terminal / CLI

### Claude Code (compatível com Anthropic)

O Claude Code e as ferramentas do Claude Agent SDK se conectam via o endpoint compatível com Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL é a RAIZ (sem /v1) — a CLI mesma adiciona /v1/messages.
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# A CLI oficial prefere ANTHROPIC_API_KEY; defina ambos para garantir.
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ **Não** coloque `/v1` em `ANTHROPIC_BASE_URL` — vira `/v1/v1/messages` e falha. Tool calls e streaming funcionam de ponta a ponta, mesmo roteados para modelos compatíveis com OpenAI.

### Codex CLI (Responses API)

O Codex se conecta via a OpenAI Responses API (`/v1/responses`); o caminho de Chat Completions foi removido do Codex em fevereiro de 2026.

```toml
# ~/.codex/config.toml
# model / model_provider são chaves na raiz do documento (devem ficar acima da [tabela]).
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex adiciona /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex só suporta a Responses API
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
// opencode.json   (ou: /connect → Other)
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

# Goose / OpenHands: prefixe o id do modelo com openai/
#   model = openai/gpt-4.1
```

### Gemini CLI

O Gemini CLI oficial tem suporte fraco para endpoints externos compatíveis com OpenAI; pode ser que você precise de um wrapper ou fork compatível com OpenAI.

---

## 🖥 Agentes IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Escolha **OpenAI Compatible** (ou **Custom OpenAI**) como provedor e cole:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ Sempre use o **slot OpenAI Compatible** — a entrada dedicada do OpenRouter é hardcoded para openrouter.ai e vai falhar. O **Cursor** exige `/v1` na base URL e um campo de chave não vazio. O **Kilo Code** tem um issue conhecido (#681) em que a base URL custom não é repassada para a listagem de modelos — digite o ID do modelo manualmente.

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

Com `model: AUTODETECT` o Continue puxa a lista de modelos automaticamente.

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

Os nomes dos campos podem variar conforme a versão do Zed — confira a documentação do Zed.

---

## 📦 SDKs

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
    base_url="https://router.pleum.ai",   # raiz, sem /v1 — o SDK adiciona /v1/messages
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # qualquer modelo do PleumRouter funciona
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 Multimodal — imagem · áudio · vídeo

Todas as modalidades são endpoints HTTP compatíveis com OpenAI sob a mesma chave. Escolha um modelo que suporte a modalidade em [`GET /v1/models`](https://pleum.ai/models).

```bash
# Geração de imagens
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# Texto para fala (devolve bytes de áudio; custo no header X-Cost-Krw)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# Fala para texto (upload multipart)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# Geração de vídeo é assíncrona: POST devolve um job_id, depois faça poll em GET /v1/jobs/{job_id}
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### Superfície da API

| Endpoint | Protocolo |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | Geração de imagens |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Vídeo assíncrono |
| `GET /v1/models` | Catálogo de modelos (público) |
| `GET /v1/credits` | Saldo |

---

## 🔌 Mais agentes

A maioria dos agentes que não aparecem aqui funciona do mesmo jeito — defina a base URL compatível com OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** e mais.

Via `/v1/messages` compatível com Anthropic: o **claude-code-router** também se conecta com `ANTHROPIC_BASE_URL`.

**IDs de modelos**: encontre-os em `GET /v1/models` ou na [página de modelos](https://pleum.ai/models). Cline, Continue, OpenCode e outros puxam a lista automaticamente. IDs no formato OpenRouter (`openai/gpt-4.1`) são convertidos automaticamente.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent e gptme são baseados em LiteLLM e se conectam diretamente — mas se você mantém um proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # prefixo openai/ → rota OpenAI-compat
      api_base: https://router.pleum.ai/v1           # NÃO adicione /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuindo

Fez o PleumRouter funcionar com uma ferramenta que não está listada aqui? PRs são bem-vindas — adicione uma seção com um snippet de config **testado** (base URL, env da chave, formato do ID do modelo e qualquer pegadinha).

## Licença

[MIT](LICENSE)
