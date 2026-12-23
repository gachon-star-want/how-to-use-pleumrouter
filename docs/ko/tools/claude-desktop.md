# Claude Desktop을 PleumRouter에 연결하기

Claude 데스크톱 앱의 개발자 모드에 있는 **Configure Third-Party Inference**에서 게이트웨이 주소와 키를 넣으면 PleumRouter로 모델을 호출합니다. 이 방식에서는 Anthropic 계정으로 로그인하지 않습니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/claude-desktop

## 무엇이 필요합니까?

Claude Desktop 앱, `plm_` [API 키](https://router.pleum.ai/keys), 크레딧이 필요합니다. 앱 전용 키를 따로 만들어 두면 폐기하기 쉽습니다.

## pleum CLI로 한 번에 할 수 있습니까?

아닙니다. 이 앱은 설정 파일이 아니라 앱 안의 폼으로 설정합니다. `pleum wire claude`는 Claude Code의 `~/.claude/settings.json`을 고치며 이 폼은 채우지 않습니다. 터미널 도구는 [Claude Code](claude-code.md)를 보십시오.

## 어떻게 설정합니까?

1. 앱에서 **Help** → **Troubleshooting** → **Enable Developer Mode**를 선택하십시오. Mac은 화면 위 메뉴바, Windows는 로그인 화면 왼쪽 위 ☰ 메뉴입니다. Anthropic 계정으로 로그인하지 마십시오.
2. **Developer** 메뉴의 **Configure Third-Party Inference**를 열고 아래 값을 넣으십시오. 주소에 `/v1`이나 끝의 `/`를 붙이지 않습니다. OIDC 칸은 비워 둡니다.

```text
Connection            Gateway
Gateway base URL      https://apirouter.pleum.ai
Credential kind       Static API key
Gateway API key       plm_xxxxxxxxxxxxxxxx
Gateway auth scheme   bearer
```

3. **Apply Changes**(버전에 따라 Apply locally)를 누르면 앱이 다시 시작됩니다. 게이트웨이로 계속하는 버튼이 보이면 그것을 고르십시오.

## 연결됐는지 어떻게 확인합니까?

앱에서 짧은 메시지를 보내 응답이 오면 성공입니다. [사용량](https://router.pleum.ai/usage)에도 요청이 보입니다. 앱이 실패하면 터미널에서 같은 엔드포인트를 먼저 시험하십시오.

```bash
export PLEUM_API_KEY="plm_xxxxxxxxxxxxxxxx"

# Same endpoint the app uses. A normal reply means the key and credits work.
curl https://apirouter.pleum.ai/v1/messages \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-5","max_tokens":64,"messages":[{"role":"user","content":"hi"}]}'
```

## 모델은 어떻게 고릅니까?

모델 칸이 있으면 `claude-sonnet-5`, `claude-opus-5-5` 같은 [카탈로그](https://router.pleum.ai/models) ID를 그대로 넣으십시오. 다른 회사 모델도 연결되지만 Anthropic이 지원하는 조합이 아닙니다.

## 무엇이 다르게 동작합니까?

| 기능 | 상태 |
|---|---|
| 스트리밍, 도구 호출 | 지원(`/v1/messages`) |
| 이미지 입력 | 모델이 지원할 때 |
| SSH, Remote Control | 게이트웨이 모드에서는 제공되지 않습니다 |
| 웹 가져오기(WebFetch) | 막히면 Allowed egress hosts에 호스트를 추가하십시오 |
| Claude 계정에 묶인 기능 | 제공되지 않을 수 있습니다 |

## 어떻게 되돌립니까?

앱 전용 키를 [키 페이지](https://router.pleum.ai/keys)에서 폐기하면 그 키로는 더 이상 호출되지 않습니다. 앱 안의 게이트웨이 설정을 해제하는 절차는 공식 문서에 없으므로 앱의 Configure Third-Party Inference 화면에서 확인하십시오.

## 자주 나는 오류는?

| 증상 | 해결 |
|---|---|
| Gateway 항목이 없습니다 | 개발자 모드를 켠 뒤 앱을 완전히 종료(Mac은 Cmd+Q)했다가 다시 여십시오 |
| 연결 오류 | Base URL이 정확히 `https://apirouter.pleum.ai`인지 확인하십시오 |
| 401 | Credential kind는 Static API key, scheme은 bearer, 키는 `plm_`인지 확인하십시오 |
| model not found | 카탈로그 ID를 확인하십시오. 402가 함께 나오면 크레딧과 키 예산을 확인하십시오 |
| 다시 열었더니 로그인 화면 | 게이트웨이로 계속하는 버튼을 고르십시오. 설정이 사라졌으면 다시 입력하십시오 |

[English](../../en/tools/claude-desktop.md)
