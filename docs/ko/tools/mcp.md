# MCP 서버

PleumRouter 공식 MCP 서버를 AI 도구에 연결하는 방법입니다. 연결하면 도구 안에서 잔액·모델·사용량을 조회하고 이미지·영상·음성을 생성할 수 있습니다.

> 공식 문서: https://router.pleum.ai/docs/integrations/mcp

## 무엇이 필요합니까?

MCP(Model Context Protocol)를 지원하는 AI 도구(예: Claude Code)와 [API 키](https://router.pleum.ai/keys) 메뉴에서 만든 `plm_` 키가 필요합니다. 모델 검색·단가 조회·비용 추정은 키 없이도 됩니다.

## Claude Code에는 어떻게 추가합니까?

서버 주소는 `https://mcp.pleum.ai/mcp`입니다.

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx

claude mcp add --transport http pleum https://mcp.pleum.ai/mcp \
  --header "Authorization: Bearer $PLEUM_API_KEY"
```

## 다른 MCP 클라이언트에는 어떻게 추가합니까?

클라이언트 설정의 `mcpServers`에 아래 항목을 추가합니다. 설정 파일 위치와 형식은 클라이언트마다 다를 수 있습니다. 키가 파일에 그대로 남으므로 저장소에 커밋하지 마십시오.

```json
{
  "mcpServers": {
    "pleum": {
      "url": "https://mcp.pleum.ai/mcp",
      "headers": { "Authorization": "Bearer plm_xxxxxxxxxxxxxxxx" }
    }
  }
}
```

## 어떤 도구를 제공합니까?

| 도구 | 하는 일 | 인증 |
|---|---|---|
| `list_models` | 모델 카탈로그 검색 | 불필요 |
| `get_model` | 모델 단가와 제공자별 정보 | 불필요 |
| `estimate_cost` | 토큰 수로 비용 추정(USD, 토큰 과금 모델) | 불필요 |
| `get_credits` | 크레딧 잔액 조회 | 필요 |
| `get_usage` | 기간별 사용 리포트 | `usage:read` 권한 키 |
| `generate_image` | 이미지 생성 | 필요 |
| `generate_video` | 영상 생성 작업 제출(비동기) | 필요 |
| `get_job` | 생성 작업 상태와 결과 조회 | 필요 |
| `generate_speech` | 텍스트를 음성으로 변환 | 필요 |

## 비용과 보관은 어떻게 됩니까?

`generate_*` 도구의 사용량은 전달한 키로 과금됩니다. `generate_image`와 `generate_video`는 `enhance_prompt`가 기본으로 켜져 있어 프롬프트 강화 1회가 텍스트 토큰 단가로 추가 청구됩니다. 끄려면 `false`를 넘기십시오. 생성된 이미지·영상·오디오는 URL로 30일간 보관됩니다. `get_job`이 돌려주는 3D 결과 URL은 예외로, 내려받을 때 API 키가 필요하고 24시간 뒤 만료됩니다. 서버는 상태를 저장하지 않으며 키는 요청 처리에만 쓰고 저장하지 않습니다.

## 연결됐는지 어떻게 확인합니까?

AI 도구에서 "남은 크레딧 얼마야?"라고 물어 `get_credits`가 호출되는지 보십시오. MCP 클라이언트 없이 JSON-RPC로 직접 확인할 수도 있습니다.

```bash
curl -X POST https://mcp.pleum.ai/mcp \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{
        "protocolVersion":"2025-03-26","capabilities":{},
        "clientInfo":{"name":"curl","version":"0"}}}'
```

```bash
export PLEUM_API_KEY=plm_xxxxxxxxxxxxxxxx

curl -X POST https://mcp.pleum.ai/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{
        "name":"get_credits","arguments":{}}}'
```

## 직접 호출로 이미지를 만들 수 있습니까?

있습니다. 이 요청은 실제로 과금됩니다.

```bash
curl -X POST https://mcp.pleum.ai/mcp \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{
        "name":"generate_image","arguments":{
          "model":"seedream-5-0-260128",
          "prompt":"a neon-lit alley in the rain, cinematic"}}}'
```

## 자주 나는 오류는 무엇입니까?

| 증상 | 조치 |
|---|---|
| 인증이 필요한 도구만 실패합니다 | `Authorization: Bearer` 헤더와 키를 확인하십시오. |
| `get_usage`가 실패합니다 | 키에 `usage:read` 권한이 있는지 확인하십시오. |
| 생성 도구가 잔액 때문에 실패합니다 | 크레딧과 키의 예산 한도를 확인하십시오. |
| 영상 결과가 바로 오지 않습니다 | 정상입니다. 영상은 비동기이므로 `get_job`으로 조회하십시오. |

[English](../../en/tools/mcp.md)
