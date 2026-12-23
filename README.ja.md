<div align="center">

# PleumRouter 利用ガイド

**1つの API キーで 350+ の AI モデルを — OpenAI 互換、KRW で課金.**

[ウェブサイト](https://router.pleum.ai) · [ドキュメント](https://router.pleum.ai/docs) · [モデル](https://router.pleum.ai/models) · [プレイグラウンド](https://router.pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-350%2B-8A2BE2)](https://router.pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

📚 [User guide](docs/en/README.md) · [사용설명서](docs/ko/README.md) · [Examples](examples/README.md)

</div>

PleumRouter は韓国市場向けに作られた AI ゲートウェイです。1つのキー(`plm_…`)、1つのベース URL、350 以上のモデル — GPT、Claude、Gemini、DeepSeek、Qwen、Solar などに対応します。**OpenAI Chat Completions**、**OpenAI Responses**、**Anthropic Messages**、**Google Gemini** に対応するため、ほぼすべてのコーディングエージェント・IDE プラグイン・SDK がわずかな設定変更で接続できます。テキスト、埋め込み、画像、音声、音楽、動画、3D まで、すべて同じキーで動きます。

**なぜ PleumRouter なのか?** プロバイダーごとに海外クレジットカードや USD 請求書を管理する代わりに、**KRW クレジットを 1 度チャージ**すれば、すべてのモデルが同じ残高から引き落とされます。モデル価格への上乗せも月額料金もなく、チャージ時にプラットフォーム手数料がかかります。韓国の税務請求書(세금계산서)は事業者認証後に申請に応じて発行され、PII マスキングは API キーごとに有効化できます。

このリポジトリは、[公式クックブック](https://router.pleum.ai/docs/cookbook)に沿った連携レシピ集です。ドキュメントと稼働中のモデルカタログとの最終照合日: 2026-12-22。

> ⚠️ API ホストは `apirouter.pleum.ai` です。以前の `router.pleum.ai/v1` ベース URL でツールを設定した場合は変更してください。

## はじめに

1. [サインアップ](https://router.pleum.ai/signup) → ダッシュボード → **API Keys** → キーを発行(`plm_` で始まる).
2. ツールのベース URL を以下に設定:

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
export OPENAI_API_BASE=https://apirouter.pleum.ai/v1
# 一部のツールは代わりに OPENAI_BASE_URL を読みます — 同じ値なので両方設定を。
export OPENAI_BASE_URL=$OPENAI_API_BASE
export OPENAI_API_KEY=$PLEUM_API_KEY
```

3. スモークテスト:

```bash
curl https://apirouter.pleum.ai/v1/chat/completions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gpt-5.5", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

現在の手数料とサインアップボーナスは[料金ページ](https://router.pleum.ai/docs/pricing)で確認できます。

## 連携

| カテゴリー | ツール |
|---|---|
| [⚡ ワンコマンドランチャー](#cli) | `pleum` CLI |
| [🤖 ターミナルコーディングエージェント](#terminal) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands, Gemini CLI, Antigravity CLI |
| [🖥 IDE / GUI エージェント](#ide) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed, Claude Desktop, Codex Desktop |
| [📦 SDK](#sdks) | OpenAI SDK (Python/JS), Anthropic SDK, Google Gen AI SDK |
| [🎨 マルチモーダル API](#multimodal) | 画像, TTS, STT, 動画, 埋め込み |
| [🔌 そのほかすべて](#more) | OpenRouter 形式 ID, LiteLLM プロキシ, 15 以上のエージェント |

---

## <a id="cli"></a>⚡ pleum CLI — 最短ルート

公式 CLI が、お気に入りのエージェントを PleumRouter に接続済みの状態で起動します。

```bash
npm install -g pleumrouter        # または: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ブラウザログイン(SSH/CI: pleum login --device)
pleum claude                      # ほかにも: pleum codex · pleum agy · pleum opencode
pleum launch aider --model gpt-5.5
pleum run gpt-5.4-mini            # ターミナルチャット REPL
pleum models                      # 料金込みの全モデル一覧
```

自動起動対応: `claude` · `codex` · `agy` · `opencode` · `aider` · `goose` · `openhands` · `omp` · `hermes` · `qwen` · `copilot` · `gemini` · `pi` · `crush` · `minimax` · `mimo` · `openclaw` · `plandex` · `interpreter`。

`pleum launch` の設定はその実行にのみ適用されます。唯一の例外は Antigravity(`agy`)で、実行中は `settings.json` が変更され、終了時に復元されます。

---

## <a id="terminal"></a>🤖 ターミナル / CLI エージェント

### Claude Code (Anthropic 互換)

Claude Code と Claude Agent SDK ツールは、Anthropic 互換の `/v1/messages` エンドポイントで接続します。

```bash
# ANTHROPIC_BASE_URL は ROOT(/v1 なし) — CLI が /v1/messages を自分で付与します。
export ANTHROPIC_BASE_URL=https://apirouter.pleum.ai
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_API_KEY=""       # 明示的に空にする必要があります

claude --model claude-sonnet-5
```

以前 Claude Code にサインインしていた場合は、`/logout` を 1 度実行して再起動し、`/status` でベース URL を確認してください。

> ⚠️ `ANTHROPIC_BASE_URL` に `/v1` を入れないでください — パスが `/v1/v1/messages` になって失敗します。ツール呼び出しとストリーミングは、OpenAI 互換モデルにルーティングされる場合でもエンドツーエンドで動作します。

### Codex CLI (Responses API)

Codex は OpenAI Responses API(`/v1/responses`)で接続します。Chat Completions のパスは 2026 年 2 月に Codex から削除されました。

```toml
# ~/.codex/config.toml
# model / model_provider は document-root キーです([table] の上に置く必要あり)。
model = "gpt-6-sol"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://apirouter.pleum.ai/v1"   # Codex が /responses を付与 → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex は Responses API のみ対応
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
// opencode.json   (または: /connect → Other)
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

# Goose のみ
export GOOSE_PROVIDER=openai
export OPENAI_HOST=https://apirouter.pleum.ai
export OPENAI_BASE_PATH=v1/chat/completions

# Goose / OpenHands: モデル id の先頭に openai/ を付けてください
#   model = openai/gpt-5.5
```

### Gemini CLI · Antigravity CLI

どちらも Google ネイティブの `/v1beta` 形式を使うため、ベース URL は `/v1beta` を付けないルートです。

```bash
export GOOGLE_GEMINI_BASE_URL=https://apirouter.pleum.ai
export GEMINI_API_KEY=plm_xxxxxxxxxxxxxxxx
export GOOGLE_API_KEY=$GEMINI_API_KEY

gemini --model google/gemini-3.8-flash
agy --model gemini-3.8-flash
```

> ⚠️ Antigravity は、`~/.gemini/antigravity-cli/settings.json` に `"modelProvider": "gemini"` がないとキーを無視します。`pleum agy` はこれを自動で処理します。

---

## <a id="ide"></a>🖥 IDE / GUI エージェント

### Cline · Roo Code · Kilo Code · Cursor

プロバイダーに **OpenAI Compatible**(または **Custom OpenAI**)を選び、以下を貼り付けます:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://apirouter.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-5.5
```

> ⚠️ 必ず **OpenAI Compatible スロット**を使ってください — 専用の OpenRouter エントリは openrouter.ai にハードコードされていて失敗します。**Cursor** はベース URL に `/v1` を含め、キー欄を空にできません。**Kilo Code**: モデル一覧が空のままの場合は、モデル ID を手動で入力してください。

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

`model: AUTODETECT` にすれば、Continue がモデル一覧を自動で取得します。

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

フィールド名は Zed のバージョンにより異なる場合があります — Zed のドキュメントを確認してください。

### Claude Desktop · Codex Desktop

**Codex Desktop**: `pleum wire codex` を実行します。専用キーと PleumRouter プロバイダーが `~/.codex/config.toml` に書き込まれ、`pleum unwire codex` を実行するまで Codex の利用分は PleumRouter クレジットに課金されます。

**Claude Desktop**: Developer Mode を有効にし(Help → Troubleshooting → Enable Developer Mode)、Developer → Configure Third-Party Inference を開いて次を入力します:

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

詳しいガイド: [Codex Desktop](https://router.pleum.ai/docs/cookbook/codex-desktop) · [Claude Desktop](https://router.pleum.ai/docs/cookbook/claude-desktop)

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
    base_url="https://apirouter.pleum.ai",   # root、/v1 なし — SDK が /v1/messages を付与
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

## <a id="multimodal"></a>🎨 マルチモーダル — 画像 · 音声 · 動画

これらのエンドポイントは同じキーを使います。パスは OpenAI に対応するものがあればそれに従いますが、受け付けるパラメータはモデルによって異なります — [API リファレンス](https://router.pleum.ai/docs/api)を参照してください。各モダリティのほかのモデルを探すには [`GET /v1/models`](https://router.pleum.ai/models) を使ってください。

```bash
# 画像生成
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "seedream-5-0-260128", "prompt": "a red bicycle", "response_format": "url" }'

# TTS(音声バイトを返却; コストは X-Cost-Krw ヘッダーで確認)
curl https://apirouter.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "gemini-3.8-flash-tts", "input": "Hello there", "voice": "Kore", "response_format": "wav" }' --output speech.wav

# STT(multipart アップロード)
curl https://apirouter.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -F model=whisper-1 -F "file=@audio.mp3;type=audio/mpeg"

# 動画生成は非同期: POST が job_id を返したら GET /v1/jobs/{job_id} でポーリング
curl https://apirouter.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "model": "dreamina-seedance-2-0-260128", "prompt": "a drone shot over a forest", "duration_seconds": 8, "resolution": "720p" }'
```

### API 構成

| エンドポイント | プロトコル |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (ストリーミング, ツール, ビジョン) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1beta/models/{model}:generateContent` | Google Gemini (Gemini CLI, Antigravity CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` · `POST /v1/images/edits` | 画像生成 · 編集 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/audio/generations` → `GET /v1/jobs/{id}` | 非同期音楽 |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 非同期動画 |
| `POST /v1/3d/generations` → `GET /v1/jobs/{id}` | 非同期 3D |
| `GET /v1/models` | モデルカタログ(公開) |
| `GET /v1/credits` | 残高 |

---

## <a id="more"></a>🔌 そのほかのエージェント

ここに記載のない大部分のエージェントも同様に動きます — OpenAI 互換のベース URL を設定するだけです:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** など。

Anthropic 互換 `/v1/messages` 経由: **claude-code-router** も `ANTHROPIC_BASE_URL` で接続できます。

**モデル ID**: `GET /v1/models` または[モデルページ](https://router.pleum.ai/models)で確認してください。Continue は一覧を自動取得しますが、OpenCode などいくつかのツールでは設定ファイルにモデルを記述する必要があります。OpenRouter 形式の ID(`openai/gpt-5.5`)は自動変換されます。

**LiteLLM プロキシ**(Aider、OpenHands、Open Interpreter、SWE-agent、gptme は LiteLLM ベースなので直接接続できます — ただし LiteLLM プロキシを運用する場合):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-5.5
    litellm_params:
      model: openai/gpt-5.5                          # openai/ 接頭辞 → OpenAI 互換ルート
      api_base: https://apirouter.pleum.ai/v1        # /chat/completions は付けないでください
      api_key: os.environ/PLEUM_API_KEY
```

---

## コントリビュート

ここに載っていないツールで PleumRouter を動かせましたか? PR をお待ちしています — **テスト済みの**設定スニペット(ベース URL、キー環境変数、モデル ID 形式、注意点を含む)とともにセクションを追加してください。

## ライセンス

[MIT](LICENSE)
