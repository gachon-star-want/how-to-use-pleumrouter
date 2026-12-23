# Image generation and editing

PleumRouter has OpenAI-compatible `POST /v1/images/generations` (create) and `POST /v1/images/edits` (edit). You can also generate from reference images. These calls are not async jobs: the response contains the result.

> Official docs: https://router.pleum.ai/docs/api/images

## How do I generate an image?

Send `model` and `prompt`. Both are required. First set your key (it looks like `plm_xxxxxxxxxxxxxxxx`) in the `PLEUM_API_KEY` environment variable.

```bash
curl https://apirouter.pleum.ai/v1/images/generations \
  -H "Authorization: Bearer $PLEUM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "seedream-5-0-260128",
    "prompt": "A red panda coding at a tiny laptop, watercolor style",
    "response_format": "url"
  }'
```

Each item in `data[]` has `url` or `b64_json`. GPT Image models always return `b64_json`, and `response_format=url` returns 400 for them. Gemini image models also always return `b64_json`. A `url` comes from the provider, so download the file right away if you want to keep it.

With the OpenAI Python SDK:

```python
# pip install openai
import base64
import os

from openai import OpenAI

client = OpenAI(api_key=os.environ["PLEUM_API_KEY"], base_url="https://apirouter.pleum.ai/v1")

# gpt-image models always return base64 data.
result = client.images.generate(
    model="gpt-image-2",
    prompt="A red panda coding at a tiny laptop, watercolor style",
)
with open("panda.png", "wb") as f:
    f.write(base64.b64decode(result.data[0].b64_json))
```

## What are the main parameters?

| Parameter | Meaning |
|---|---|
| `n` | Number of images. Default 1. GPT Image and Muse Image accept 1-10, Seedream 5 / 4.5 / 4.0 accept 1-15, Gemini image models accept 1 only. |
| `size` | Output size. Seedream 5 takes `2k`, `3k`, `4k`; 4.5 takes `2k`, `4k`; 4.0 takes `1k`, `2k`, `4k`. Send them in lowercase. |
| `quality`, `output_format`, `background` | Support differs by model. `quality` is GPT Image only. `output_format` works on GPT Image, Muse Image and MiniMax-H3-Image. `background` works on GPT Image and Gemini Nano Banana 3. |
| `aspect_ratio`, `image_size` | Gemini image only. `image_size` is `512`, `1K`, `2K` or `4K`; allowed values differ by model. |
| `Idempotency-Key` header | Optional, up to 128 characters. The same key and body replay the stored response for 24 hours. A different body returns 422. |

Unrecognized fields are ignored and named in the `X-Pleum-Ignored-Params` response header. GPT Image can stream partial images over SSE with `stream=true` and `partial_images` (0-3). See the official page for its conditions and billing rules.

## How do I edit an image?

Send the source file and an instruction to `/v1/images/edits` as `multipart/form-data`. Only models whose `operations` in `GET /v1/models` include `image.edit` work.

```python
# pip install openai
# Needs ./source.png (JPEG, PNG or WebP).
import base64
import os

from openai import OpenAI

client = OpenAI(api_key=os.environ["PLEUM_API_KEY"], base_url="https://apirouter.pleum.ai/v1")

with open("source.png", "rb") as image:
    result = client.images.edit(
        model="gpt-image-2",
        image=image,
        prompt="Add a red hat to the subject",
    )
with open("edited.png", "wb") as f:
    f.write(base64.b64decode(result.data[0].b64_json))
```

- Files must be JPEG, PNG or WebP, up to 25 MiB each and 48 MiB in total.
- GPT Image and MiniMax-H3-Image accept up to 16 input images, Muse Image up to 10.
- `mask` is optional. It must be a PNG under 4,000,000 bytes. Muse Image and MiniMax-H3-Image do not accept it.
- GPT Image edits return `b64_json`, and `response_format=url` returns 400 for them.

## How do I use reference images?

Put image URLs in `image` (one) or `images` (a list) on a generation request. Upload a local file first with `POST /v1/media/images`.

```python
# pip install requests
# Needs ./reference.png. Uploads it, then generates a new image from it.
import base64
import os

import requests

BASE = "https://apirouter.pleum.ai/v1"
HEADERS = {"Authorization": f"Bearer {os.environ['PLEUM_API_KEY']}"}

with open("reference.png", "rb") as f:
    upload = requests.post(f"{BASE}/media/images", headers=HEADERS,
                           files={"file": ("reference.png", f, "image/png")}, timeout=60)
upload.raise_for_status()

resp = requests.post(f"{BASE}/images/generations", headers=HEADERS, json={
    "model": "seedream-5-0-260128",
    "prompt": "A red panda in this style",
    "images": [upload.json()["url"]],
}, timeout=300)
resp.raise_for_status()

item = resp.json()["data"][0]
if item.get("url"):
    # No API key here: the image URL belongs to another host.
    data = requests.get(item["url"], timeout=120).content
else:
    data = base64.b64decode(item["b64_json"])
with open("result.png", "wb") as f:
    f.write(data)
```

- Uploads can be PNG, JPEG or WebP up to 25 MiB and are kept for at most 24 hours. Use them with the same key, owner and organization.
- Only some models accept references. Seedream 5 / 4.5 / 4.0 take up to 14, the Dola Seedream 5 Pro, 5 flash and 5.5 models up to 10, and Gemini image models up to 14. For Seedream 5 / 4.5 / 4.0, references plus outputs must be 15 or fewer.
- Other models return 400. For GPT Image and Muse Image, use the edit API.

## How do I check cost and errors?

The billing unit follows the model's `price_unit` (per image or per token). The response reports `cost` (it may be omitted if settlement is late). Current prices are at https://router.pleum.ai/models. An `n`, `size` or reference count beyond the model's limit returns 400. Values outside the request schema (`n` outside 1-15 on generation or 1-10 on edits, more than 14 `images`, a prompt over 32,000 characters) return 422. An oversized file returns 413, a wrong file type 415. See also [Errors and limits](errors-and-limits.md) and [Video](video.md).

[한국어](../ko/images.md)
