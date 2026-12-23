# PleumRouter 사용설명서

PleumRouter는 API 키 하나로 여러 회사의 AI 모델을 쓰고 원화로 결제하는 AI 게이트웨이입니다. 처음이라면 [시작하기](getting-started.md)를, 쓰는 도구가 정해져 있다면 [도구 연결](#도구-연결)을 먼저 보십시오.

> 공식 문서: https://router.pleum.ai/docs

이 문서와 공식 문서가 다르면 공식 문서가 맞습니다. 단가와 수수료는 바뀔 수 있으므로 [요금 문서](https://router.pleum.ai/docs/pricing)와 [모델 목록](https://router.pleum.ai/models)에서 확인하십시오.

## 처음 시작할 때

| 문서 | 내용 |
|---|---|
| [PleumRouter 시작하기](getting-started.md) | 가입부터 첫 호출, 비용 확인까지 |
| [터미널이 처음인 분을 위한 Claude Code·Codex 연결](for-beginners.md) | 터미널을 처음 쓰는 분을 위한 Claude Code·Codex 연결 |
| [대시보드 사용 안내](dashboard.md) | 웹 콘솔에서 키·예산·사용량을 보는 곳 |
| [PleumRouter 용어집](glossary.md) | 용어 설명 |
| [자주 묻는 질문 (FAQ)](faq.md) | 자주 묻는 질문 |
| [문제 해결](troubleshooting.md) | 증상별 원인과 해결 |

## 요금과 팀

| 문서 | 내용 |
|---|---|
| [과금과 결제](billing.md) | 충전, 과금 방식, 세금계산서, 환불 |
| [비용 관리](cost-control.md) | 예산 한도와 사용량 리포트 |
| [팀 관리](teams.md) | Workspace 초대, 역할, 팀 예산 |
| [학생·연구비·지원사업 결제](funding.md) | 학생 혜택, 연구비, 지원사업 결제 |

## 모델과 라우팅

| 문서 | 내용 |
|---|---|
| [모델](models.md) | 모델 고르기와 모델 ID 표기 |
| [라우팅](routing.md) | 재시도, 폴백, Auto, 라우팅 정책, 프리셋 |
| [프롬프트 캐싱](caching.md) | 프롬프트 캐싱으로 입력 비용 줄이기 |
| [BYOK(본인 API 키 사용)](byok.md) | 본인의 프로바이더 키 사용 |
| [OpenRouter에서 PleumRouter로 이전하기](migrate-from-openrouter.md) | OpenRouter에서 옮기기 |

## API

| 문서 | 내용 |
|---|---|
| [API 기본 사용법](api-basics.md) | 인증, base URL, 네 가지 요청 형식 |
| [채팅 기능: 도구 호출, 구조화 출력, 이미지 입력, 추론, 웹 검색](chat-features.md) | 도구 호출, 구조화 출력, 이미지 입력, 추론, 웹 검색 |
| [오류와 사용 한도](errors-and-limits.md) | 오류 코드, 재시도, 호출 한도 |
| [API 색인](api-index.md) | 전체 엔드포인트 표 |
| [이미지 생성과 편집](images.md) | 이미지 생성과 편집 |
| [음성 합성, 받아쓰기, 실시간 음성](audio.md) | 음성 합성, 받아쓰기, 실시간 음성 |
| [영상 생성](video.md) | 영상 생성과 작업 조회 |
| [음악 생성과 3D 생성](music-and-3d.md) | 음악과 3D 생성 |
| [보안과 개인정보](security-and-privacy.md) | 키 관리, 개인정보 마스킹, 데이터 위치 |

## 도구 연결

| 문서 | 내용 |
|---|---|
| [pleum CLI 사용 설명서](tools/cli.md) | pleum CLI 전체 설명서 |
| [Claude Code를 PleumRouter에 연결하기](tools/claude-code.md) | Claude Code |
| [Claude Desktop을 PleumRouter에 연결하기](tools/claude-desktop.md) | Claude Desktop |
| [Codex CLI를 PleumRouter에 연결하기](tools/codex.md) | Codex CLI |
| [Codex Desktop을 PleumRouter에 연결하기](tools/codex-desktop.md) | Codex Desktop |
| [OpenCode를 PleumRouter에 연결하기](tools/opencode.md) | OpenCode |
| [Gemini CLI를 PleumRouter에 연결하기](tools/gemini-cli.md) | Gemini CLI |
| [Antigravity CLI(agy)를 PleumRouter에 연결하기](tools/antigravity.md) | Antigravity CLI |
| [Cursor](tools/cursor.md) | Cursor |
| [Cline · Roo Code · Kilo Code](tools/cline-roo-kilo.md) | Cline, Roo Code, Kilo Code |
| [Continue](tools/continue.md) | Continue |
| [Zed](tools/zed.md) | Zed |
| [Aider](tools/aider.md) | Aider |
| [Goose](tools/goose.md) | Goose |
| [OpenHands](tools/openhands.md) | OpenHands |
| [Crush](tools/crush.md) | Crush |
| [Qwen Code](tools/qwen-code.md) | Qwen Code |
| [그 밖의 코딩 에이전트](tools/more-agents.md) | MiniMax Code, MiMo Code, OpenClaw 등 |
| [LiteLLM](tools/litellm.md) | LiteLLM 프록시 |
| [MCP 서버](tools/mcp.md) | 공식 MCP 서버 |
| [AI SDK](tools/ai-sdk.md) | Vercel AI SDK |
| [GitHub Actions](tools/github-actions.md) | GitHub Actions |

바로 실행할 수 있는 코드는 [예제 모음](../../examples/README.md)에 있습니다. 틀린 내용은 [이슈](https://github.com/gachon-star-want/how-to-use-pleumrouter/issues/new/choose)로 알려 주십시오.

[English](../en/README.md)
