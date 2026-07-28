<div align="center">

# PleumRouter 利用ガイド

**1つの API キーで 480+ の AI モデルを — OpenAI 互換、KRW で課金.**

[ウェブサイト](https://pleum.ai) · [ドキュメント](https://pleum.ai/docs) · [モデル](https://pleum.ai/models) · [プレイグラウンド](https://pleum.ai/playground)

[![npm](https://img.shields.io/npm/v/pleumrouter?label=pleum%20CLI)](https://www.npmjs.com/package/pleumrouter)
[![models](https://img.shields.io/badge/models-480%2B-8A2BE2)](https://pleum.ai/models)
[![providers](https://img.shields.io/badge/providers-65-blue)](https://pleum.ai/models)

English · [한국어](README.ko.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt-BR.md) · [Русский](README.ru.md) · [Italiano](README.it.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Türkçe](README.tr.md) · [Tiếng Việt](README.vi.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [العربية](README.ar.md) · [فارسی](README.fa.md) · [עברית](README.he.md) · [Ελληνικά](README.el.md) · [Українська](README.uk.md) · [Čeština](README.cs.md) · [Slovenčina](README.sk.md) · [Română](README.ro.md) · [Magyar](README.hu.md) · [Svenska](README.sv.md) · [Dansk](README.da.md) · [Norsk](README.nb.md) · [Suomi](README.fi.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Српски](README.sr.md) · [Slovenščina](README.sl.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Eesti](README.et.md) · [Kiswahili](README.sw.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [ខ្មែរ](README.km.md) · [မြန်မာ](README.my.md) · [नेपाली](README.ne.md) · [Монгол](README.mn.md) · [ქართული](README.ka.md) · [Հայերեն](README.hy.md) · [አማርኛ](README.am.md) · [Filipino](README.tl.md) · [Català](README.ca.md) · [Íslenska](README.is.md)

</div>

PleumRouter は韓国市場向けに作られた AI ゲートウェイです。1つのキー(`plm_…`)、1つのベース URL、65 社のプロバイダーが提供する 480 以上のモデル — GPT、Claude、Gemini、DeepSeek、Qwen、EXAONE などに対応します。**OpenAI Chat Completions**、**Anthropic Messages**、**OpenAI Responses** のいずれにも対応するため、ほぼすべてのコーディングエージェント・IDE プラグイン・SDK が設定 1 行の変更で接続できます。テキスト、埋め込み、画像、音声、動画まで、すべて同じキーで動きます。

**なぜ PleumRouter なのか?** プロバイダーごとに海外クレジットカードや USD 請求書を管理する代わりに、**KRW クレジットを 1 度チャージ**すれば、OpenAI・Anthropic・Google をはじめ全 65 社のモデルが同じ残高から引き落とされます。韓国の税務請求書(세금계산서、韓国版適格請求書)の発行にも対応。サインアップで **₩1,000 の無料クレジット**、初回チャージで **₩5,000 のボーナス**を進呈します。韓国の PIPA(個人情報保護法)準拠も組み込み済みです。

このリポジトリは**検証済みの連携レシピ集**です。以下のスニペットはすべて実ゲートウェイでテストしています。

## はじめに

1. [サインアップ](https://pleum.ai/signup) → ダッシュボード → **API Keys** → キーを発行(`plm_` で始まる).
2. ツールのベース URL を以下に設定:

```bash
export OPENAI_API_BASE=https://router.pleum.ai/v1
export OPENAI_API_KEY=plm_xxxxxxxxxxxxxxxx
# 一部のエージェント(OpenCode, Crush)は PLEUM_API_KEY を読みます — 同じキーなので両方設定を。
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx
```

3. スモークテスト:

```bash
curl https://router.pleum.ai/v1/models \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx"
```

サインアップで ₩1,000 の無料クレジット、初回チャージで ₩5,000 のボーナスがもらえます。

## 連携

| カテゴリー | ツール |
|---|---|
| [⚡ ワンコマンドランチャー](#-pleum-cli--the-fast-path) | `pleum` CLI |
| [🤖 ターミナルコーディングエージェント](#-terminal--cli-agents) | Claude Code, Codex CLI, Aider, OpenCode, Crush, Goose, OpenHands |
| [🖥 IDE / GUI エージェント](#-ide--gui-agents) | Cline, Roo Code, Kilo Code, Cursor, Continue.dev, Zed |
| [📦 SDK](#-sdks) | OpenAI SDK (Python/JS), Anthropic SDK |
| [🎨 マルチモーダル API](#-multimodal--image--audio--video) | 画像, TTS, STT, 動画, 埋め込み |
| [🔌 そのほかすべて](#-more-agents) | OpenRouter 形式 ID, LiteLLM プロキシ, 15 以上のエージェント |

---

## ⚡ pleum CLI — 最短ルート

公式 CLI が、お気に入りのエージェントを PleumRouter に接続済みの状態で起動します。設定ファイルは一切触りません。

```bash
npm install -g pleumrouter        # または: curl -fsSL https://router.pleum.ai/install | sh

pleum login                       # ブラウザログイン、キー自動発行・保存
pleum launch claude --model claude-sonnet-4-6
pleum launch codex  --model gpt-4.1
pleum run gpt-4.1                 # ターミナルチャット REPL
pleum models                      # 料金込みの全モデル一覧
```

自動起動対応: `claude` · `aider` · `codex` · `goose` · `openhands`(`opencode` · `crush` は設定スニペットを提供)。既存のツール設定は一切変更されません。

---

## 🤖 ターミナル / CLI エージェント

### Claude Code (Anthropic 互換)

Claude Code と Claude Agent SDK ツールは、Anthropic 互換の `/v1/messages` エンドポイントで接続します。

```bash
# ANTHROPIC_BASE_URL は ROOT(/v1 なし) — CLI が /v1/messages を自分で付与します。
export ANTHROPIC_BASE_URL=https://router.pleum.ai
# 公式 CLI は ANTHROPIC_API_KEY を優先します — 念のため両方設定を。
export ANTHROPIC_API_KEY=plm_xxxxxxxxxxxxxxxx
export ANTHROPIC_AUTH_TOKEN=plm_xxxxxxxxxxxxxxxx

claude --model anthropic/gpt-4.1
```

> ⚠️ `ANTHROPIC_BASE_URL` に `/v1` を入れないでください — パスが `/v1/v1/messages` になって失敗します。ツール呼び出しとストリーミングは、OpenAI 互換モデルにルーティングされる場合でもエンドツーエンドで動作します。

### Codex CLI (Responses API)

Codex は OpenAI Responses API(`/v1/responses`)で接続します。Chat Completions のパスは 2026 年 2 月に Codex から削除されました。

```toml
# ~/.codex/config.toml
# model / model_provider は document-root キーです([table] の上に置く必要あり)。
model = "gpt-4.1"
model_provider = "pleum"

[model_providers.pleum]
name = "PleumRouter"
base_url = "https://router.pleum.ai/v1"   # Codex が /responses を付与 → /v1/responses
env_key = "PLEUM_API_KEY"
wire_api = "responses"                      # Codex は Responses API のみ対応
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
// opencode.json   (または: /connect → Other)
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

# Goose / OpenHands: モデル id の先頭に openai/ を付けてください
#   model = openai/gpt-4.1
```

### Gemini CLI

上流の Gemini CLI は外部 OpenAI 互換エンドポイントのサポートが弱いため、OpenAI 互換ラッパーやフォークが必要になる場合があります。

---

## 🖥 IDE / GUI エージェント

### Cline · Roo Code · Kilo Code · Cursor

プロバイダーに **OpenAI Compatible**(または **Custom OpenAI**)を選び、以下を貼り付けます:

```text
API Provider   →  OpenAI Compatible
Base URL       →  https://router.pleum.ai/v1
API Key        →  plm_xxxxxxxxxxxxxxxx
Model ID       →  gpt-4.1
```

> ⚠️ 必ず **OpenAI Compatible スロット**を使ってください — 専用の OpenRouter エントリは openrouter.ai にハードコードされていて失敗します。**Cursor** はベース URL に `/v1` を含め、キー欄を空にできません。**Kilo Code** にはカスタムベース URL がモデル一覧取得に渡らない既知の問題(#681)があるため、モデル ID を手動で入力してください。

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

`model: AUTODETECT` にすれば、Continue がモデル一覧を自動で取得します。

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

フィールド名は Zed のバージョンにより異なる場合があります — Zed のドキュメントを確認してください。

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
    base_url="https://router.pleum.ai",   # root、/v1 なし — SDK が /v1/messages を付与
    api_key="plm_xxxxxxxxxxxxxxxx",
)

msg = client.messages.create(
    model="gpt-4.1",                      # PleumRouter の任意のモデルで動作
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello!"}],
)
print(msg.content)
```

---

## 🎨 マルチモーダル — 画像 · 音声 · 動画

すべてのモダリティは同じキーで叩ける OpenAI 互換 HTTP エンドポイントです。[`GET /v1/models`](https://pleum.ai/models) でモダリティ対応モデルを選んでください。

```bash
# 画像生成
curl https://router.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a red bicycle", "n": 1, "size": "1024x1024" }'

# TTS(音声バイトを返却; コストは X-Cost-Krw ヘッダーで確認)
curl https://router.pleum.ai/v1/audio/speech \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "input": "Hello there", "voice": "alloy" }' --output speech.mp3

# STT(multipart アップロード)
curl https://router.pleum.ai/v1/audio/transcriptions \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -F model=MODEL_ID -F file=@audio.mp3

# 動画生成は非同期: POST が job_id を返したら GET /v1/jobs/{job_id} でポーリング
curl https://router.pleum.ai/v1/video/generations \
  -H "Authorization: Bearer plm_xxxxxxxxxxxxxxxx" \
  -H "Content-Type: application/json" \
  -d '{ "model": "MODEL_ID", "prompt": "a drone shot over a forest" }'
```

### API 構成

| エンドポイント | プロトコル |
|---|---|
| `POST /v1/chat/completions` | OpenAI Chat Completions (ストリーミング, ツール, ビジョン) |
| `POST /v1/messages` | Anthropic Messages (Claude Code, Agent SDK) |
| `POST /v1/responses` | OpenAI Responses (Codex CLI) |
| `POST /v1/embeddings` | OpenAI Embeddings |
| `POST /v1/images/generations` | 画像生成 |
| `POST /v1/audio/speech` · `POST /v1/audio/transcriptions` | TTS · STT |
| `POST /v1/video/generations` → `GET /v1/jobs/{id}` | 非同期動画 |
| `GET /v1/models` | モデルカタログ(公開) |
| `GET /v1/credits` | 残高 |

---

## 🔌 そのほかのエージェント

ここに記載のない大部分のエージェントも同様に動きます — OpenAI 互換のベース URL を設定するだけです:

**OpenHands · Open Interpreter · SWE-agent · Qwen Code · MetaGPT · GPT-Pilot · ChatDev · Tabby (chat) · Dyad · Plandex · bolt.diy · Forge · Kimi CLI · gptme · Letta** など。

Anthropic 互換 `/v1/messages` 経由: **claude-code-router** も `ANTHROPIC_BASE_URL` で接続できます。

**モデル ID**: `GET /v1/models` または[モデルページ](https://pleum.ai/models)で確認してください。Cline、Continue、OpenCode などは一覧を自動取得します。OpenRouter 形式の ID(`openai/gpt-4.1`)は自動変換されます。

**LiteLLM プロキシ**(Aider、OpenHands、Open Interpreter、SWE-agent、gptme は LiteLLM ベースなので直接接続できます — ただし LiteLLM プロキシを運用する場合):

```yaml
# litellm config.yaml
model_list:
  - model_name: pleum-gpt-4.1
    litellm_params:
      model: openai/gpt-4.1                          # openai/ 接頭辞 → OpenAI 互換ルート
      api_base: https://router.pleum.ai/v1           # /chat/completions は付けないでください
      api_key: os.environ/PLEUM_API_KEY
```

---

## コントリビュート

ここに載っていないツールで PleumRouter を動かせましたか? PR をお待ちしています — **テスト済みの**設定スニペット(ベース URL、キー環境変数、モデル ID 形式、注意点を含む)とともにセクションを追加してください。

## ライセンス

[MIT](LICENSE)
