# Contributing / 기여 안내

Fixes to wrong settings, dead links and missing tools are welcome, in English or Korean.
틀린 설정, 죽은 링크, 빠진 도구를 고치는 PR을 환영합니다. 한국어로 쓰셔도 됩니다.

## Adding or fixing a page

1. Edit both `docs/ko/<page>.md` and `docs/en/<page>.md` so they say the same thing. If you only write one language, open the PR anyway and say so.
2. Test the snippet yourself and write the tool version in the PR.
3. Use `plm_xxxxxxxxxxxxxxxx` as the placeholder key and `PLEUM_API_KEY` as the variable name. Never commit a real key.
4. Link to the [pricing page](https://router.pleum.ai/docs/pricing) or [model list](https://router.pleum.ai/models) instead of writing prices, fees or model counts. They change often.
5. Run the checks:

```bash
python3 scripts/check.py --online
```

The same check runs on every PR and every Monday, so retired model IDs and dead links show up as a failed run.

## The translated READMEs

`README.<language>.md` files are aligned line by line with `README.md`. If you change a line in one, change the same line number in the others, or say in the PR that translations still need it. Corrections from native speakers are especially welcome: the translations have not had a native review.

## Questions about your account

This repo covers the guide only. For billing, account or API problems, email support@pleum.ai.
계정·결제 문의는 support@pleum.ai로 보내 주십시오.
