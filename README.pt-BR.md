<div align="center">

# Como usar o PleumRouter

**Uma única API key para 350+ modelos de IA — compatível com OpenAI, cobrado em KRW.**

[Site](https://router.pleum.ai) · [Docs](https://router.pleum.ai/docs) · [Modelos](https://router.pleum.ai/models) · [Playground](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter é um gateway de IA feito para o mercado coreano: uma chave (`plm_…`), uma base URL, 350+ modelos — GPT, Claude, Gemini, DeepSeek, Qwen, Solar e mais. Ele fala **OpenAI Chat Completions**, **OpenAI Responses**, **Anthropic Messages** e **Google Gemini**, então quase todo agente de código, plugin de IDE e SDK se conecta com uma pequena mudança de configuração. Texto, embeddings, imagem, voz, música, vídeo e 3D passam todos pela mesma chave.

**Por que PleumRouter?** Em vez de lidar com cartões de crédito estrangeiros e faturas em USD por provedor, você recarrega **crédito em KRW uma única vez** e todos os modelos consomem do mesmo saldo. Não há acréscimo sobre os preços dos modelos nem mensalidade; uma taxa de plataforma é aplicada na recarga. As notas fiscais coreanas (세금계산서) são emitidas mediante solicitação após a verificação da empresa, e o mascaramento de PII pode ser ativado por API key.

Este repositório reúne receitas de integração que seguem o [cookbook oficial](https://router.pleum.ai/docs/cookbook). Última conferência com a documentação e o catálogo de modelos em produção: 2026-12-22.

> ⚠️ O host da API é `apirouter.pleum.ai`. Se você configurou alguma ferramenta com a base URL antiga `router.pleum.ai/v1`, altere-a.

## Começando

1. [Cadastre-se](https://router.pleum.ai/signup) → Dashboard → **API Keys** → emita uma chave (começa com `plm_`).
2. Aponte sua ferramenta para a base URL:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# Algumas ferramentas leem OPENAI_BASE_URL em vez disso — mesmo valor, defina as duas.
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. Teste de fumaça:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

As taxas atuais e os bônus de cadastro estão na [página de preços](https://router.pleum.ai/docs/pricing).

## Integrações

| Categoria | Ferramentas |
|---|---|
| [⚡ Lançador de um comando](#cli) | `pleum` CLI |
| [🤖 Agentes de código no terminal](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 Agentes IDE / GUI](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDKs](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 API multimodal](#multimodal) | Imagens, TTS, STT, Vídeo, Embeddings |
| [🔌 Todo o resto](#more) | IDs no estilo OpenRouter, proxy LiteLLM, mais de 15 agentes |

---

## <a id="cli"></a>⚡ pleum CLI — o caminho rápido

A CLI oficial inicia seu agente favorito já conectado ao PleumRouter.

```bash
npm install -g pleumrouter        # ou: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # login pelo navegador (SSH/CI: pleum login --device)
pleum claude                      # também: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # REPL de chat no terminal
pleum models                      # lista todos os modelos com preços
```

Suportados para inicialização automática: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`.

`pleum launch` aplica suas configurações apenas àquela execução. A única exceção é o Antigravity (`agy`): o `settings.json` dele é alterado durante a execução e restaurado ao sair.

---

## <a id="terminal"></a>🤖 Agentes de terminal / CLI

### Claude Code (compatível com Anthropic)

O Claude Code e as ferramentas do Claude Agent SDK se conectam via o endpoint compatível com Anthropic `/v1/messages`.

```bash
# ANTHROPIC_BASE_URL é a RAIZ (sem /v1) — a CLI mesma adiciona /v1/messages.
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # precisa estar explicitamente vazia

claude --model claude-sonnet-5
```

Se você já estava conectado ao Claude Code, execute `/logout` uma vez, reinicie-o e confira a base URL com `/status`.

> ⚠️ **Não** coloque `/v1` em `ANTHROPIC_BASE_URL` — vira `/v1/v1/messages` e falha. Tool calls e streaming funcionam de ponta a ponta, mesmo roteados para modelos compatíveis com OpenAI.

### Codex CLI (Responses API)

O Codex se conecta via a OpenAI Responses API (`/v1/responses`); o caminho de Chat Completions foi removido do Codex em fevereiro de 2026.

```toml
# ~/.codex/config.toml
# model / model_provider são chaves na raiz do documento (devem ficar acima da [tabela]).
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex adiciona /responses → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex só suporta a Responses API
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
// opencode.json   (ou: /connect → Other)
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

# Somente Goose
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: prefixe o id do modelo com openai/
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

Ambos usam o formato nativo `/v1beta` do Google, então a base URL é a raiz sem `/v1beta`.

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ O Antigravity ignora a chave a menos que `~/.gemini/antigravity-cli/settings.json` contenha `"modelProvider": "gemini"`. O `pleum agy` cuida disso para você.

---

## <a id="ide"></a>🖥 Agentes IDE / GUI

### Cline · Roo Code · Kilo Code · Cursor

Escolha **OpenAI Compatible** (ou **Custom OpenAI**) como provedor e cole:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ Use sempre o **slot OpenAI Compatible** — a entrada dedicada do OpenRouter está fixada em openrouter.ai e vai falhar. O **Cursor** exige `/v1` na base URL e um campo de chave não vazio. **Kilo Code**: se a lista de modelos continuar vazia, informe o ID do modelo manualmente.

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

Com `model: AUTODETECT` o Continue puxa a lista de modelos automaticamente.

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

Os nomes dos campos podem variar conforme a versão do Zed — confira a documentação do Zed.

### Claude Desktop · Codex Desktop

**Codex Desktop**: execute `pleum wire codex`. Ele grava uma chave dedicada e o provedor PleumRouter em `~/.codex/config.toml`, e o uso do Codex passa a ser cobrado do seu crédito PleumRouter até você executar `pleum unwire codex`.

**Claude Desktop**: ative o Developer Mode (Help → Troubleshooting → Enable Developer Mode), abra Developer → Configure Third-Party Inference e informe:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

Guias completos: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # raiz, sem /v1 — o SDK acrescenta /v1/messages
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

## <a id="multimodal"></a>🎨 Multimodal — imagem · áudio · vídeo

Esses endpoints usam a mesma chave. Os caminhos seguem os da OpenAI quando existem, mas os parâmetros aceitos dependem do modelo — veja a [referência da API](https://router.pleum.ai/docs/api). Para encontrar outros modelos para cada modalidade, use [`GET /v1/models`](https://router.pleum.ai/models).

```bash
# Geração de imagens
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# Texto para fala (devolve bytes de áudio; custo no header X-Cost-Krw)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# Fala para texto (upload multipart)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# Geração de vídeo é assíncrona: POST devolve um job_id, depois faça poll em GET /v1/jobs/{job_id}
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### Superfície da API

| Endpoint | Protocolo |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (streaming, tools, vision) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | Geração · edição de imagens |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | Música assíncrona |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | Vídeo assíncrono |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 3D assíncrono |
| `GET /v1/models` | Catálogo de modelos (público) |
| `GET /v1/credits` | Saldo |

---

## <a id="more"></a>🔌 Mais agentes

A maioria dos agentes que não aparecem aqui funciona do mesmo jeito — defina a base URL compatível com OpenAI:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** e mais.

Via `/v1/messages` compatível com Anthropic: o **claude-code-router** também se conecta com `ANTHROPIC_BASE_URL`.

**IDs de modelos**: encontre-os em `GET /v1/models` ou na [página de modelos](https://router.pleum.ai/models). O Continue busca a lista automaticamente; o OpenCode e alguns outros precisam que os modelos sejam escritos no arquivo de configuração. IDs no formato OpenRouter (`openai/gpt-5.5`) são convertidos automaticamente.

**Proxy LiteLLM** (Aider, OpenHands, Open Interpreter, SWE-agent e gptme são baseados em LiteLLM e se conectam diretamente — mas se você mantém um proxy LiteLLM):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # prefixo openai/ → rota OpenAI-compat
      api_base: https://apirouter.pleum.ai/v1        # NÃO acrescente /chat/completions
      api_key: os.environ/PLEUM_API_KEY
```

---

## Contribuindo

Fez o PleumRouter funcionar com uma ferramenta que não está listada aqui? PRs são bem-vindas — adicione uma seção com um snippet de config **testado** (base URL, env da chave, formato do ID do modelo e qualquer pegadinha).

## Licença

[MIT](LICENSE)
