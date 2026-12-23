# GitHub Actions

GitHub Actions에서 Claude Code Action을 PleumRouter로 실행하는 방법입니다. 저장소 시크릿에 `plm_` 키를 두고 `ANTHROPIC_BASE_URL`을 지정합니다.

> 공식 문서: https://router.pleum.ai/docs/cookbook/claude-code#github-actions

## 무엇이 필요합니까?

GitHub 저장소와 `plm_` 키가 필요합니다. 저장소 시크릿 `PLEUM_API_KEY`에 키를 저장합니다. 워크플로 파일에 키를 직접 적지 마십시오. CI 전용 키를 따로 만들어 예산 한도를 걸어 두는 것을 권장합니다.

## Claude Code Action은 어떻게 설정합니까?

공식 [Claude Code GitHub Action](https://github.com/anthropics/claude-code-action)에 아래처럼 키를 두 곳에 씁니다. 액션은 `anthropic_api_key` 입력이 있어야 실행되고, 실제 요청은 `env`의 `ANTHROPIC_BASE_URL`과 `ANTHROPIC_AUTH_TOKEN`을 따라 PleumRouter로 갑니다. `ANTHROPIC_BASE_URL`에는 `/v1`을 붙이지 마십시오.

```yaml
# .github/workflows/claude.yml (step inside your job)
- name: Run Claude Code
  uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.PLEUM_API_KEY }}
  env:
    ANTHROPIC_BASE_URL: https://apirouter.pleum.ai
    ANTHROPIC_AUTH_TOKEN: ${{ secrets.PLEUM_API_KEY }}
```

위 코드는 step 하나입니다. 트리거와 권한 설정은 액션 저장소의 안내를 따르십시오. 모델 선택은 [Claude Code](claude-code.md)를 보십시오.

## 연결됐는지 어떻게 확인합니까?

아래 워크플로를 Actions 탭에서 수동 실행해 키와 주소를 먼저 확인합니다. 응답 JSON이 출력되면 정상입니다. 이 요청은 소액 과금됩니다.

```yaml
# .github/workflows/pleum-check.yml
name: pleum-check
on: workflow_dispatch
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - name: Call PleumRouter
        env:
          PLEUM_API_KEY: ${{ secrets.PLEUM_API_KEY }}
        run: |
          curl --fail-with-body https://apirouter.pleum.ai/v1/chat/completions \
            -H "Authorization: Bearer $PLEUM_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{ "model": "gpt-5.4-mini", "messages": [{ "role": "user", "content": "Hello!" }] }'
```

그다음 Action 실행 후 [대시보드](https://router.pleum.ai/dashboard)의 사용 내역에 요청이 보이는지 확인하십시오.

## 자주 나는 오류는 무엇입니까?

| 증상 | 조치 |
|---|---|
| 액션이 시작되지 않습니다 | `anthropic_api_key` 입력을 넣었는지 확인하십시오. |
| 404 `/v1/v1/messages` | `ANTHROPIC_BASE_URL`에서 `/v1`을 빼십시오. |
| `401 Unauthorized` | 시크릿 이름과 키 값을 확인하십시오. |
| `402 Payment Required` | 크레딧 잔액과 키의 예산 한도를 확인하십시오. |
| `400` (지원하지 않는 모델) | [모델 목록](https://router.pleum.ai/models)에 있는 ID를 사용하십시오. |

[English](../../en/tools/github-actions.md)
