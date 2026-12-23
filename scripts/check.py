#!/usr/bin/env python3
"""Check that this guide still matches the live product.

Usage: python3 scripts/check.py [--online]
  default   local checks only: links, anchors, code syntax, retired hosts
  --online  also check model ids against the live catalog and external links
"""
import ast
import json
import re
import sys
import tomllib
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts and "node_modules" not in p.parts]
MD = [p for p in FILES if p.suffix == ".md"]
errors: list[str] = []


def fail(path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def slug(heading: str) -> str:
    text = re.sub(r"<[^>]+>", "", heading)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).replace("`", "").replace("*", "").strip().lower()
    keep = (c for c in text if c in " -_" or unicodedata.category(c)[0] in "LMN")
    return "".join(keep).replace(" ", "-")


def outside_code(text: str) -> str:
    return re.sub(r"^\s*(```|~~~).*?^\s*\1\s*$", "", text, flags=re.S | re.M)


def anchors(path: Path) -> set[str]:
    text = outside_code(path.read_text(encoding="utf-8"))
    found = set(re.findall(r'<a (?:id|name)="([^"]+)"', text))
    seen: dict[str, int] = {}
    for heading in re.findall(r"^#{1,6}\s+(.*)$", text, re.M):
        base = slug(heading)
        n = seen.get(base, 0)
        seen[base] = n + 1
        found.add(f"{base}-{n}" if n else base)
    return found


def check_links(path: Path) -> None:
    text = re.sub(r"`[^`\n]*`", "", outside_code(path.read_text(encoding="utf-8")))
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"[a-z]+:", target):
            continue
        name, _, anchor = target.partition("#")
        dest = (path.parent / name).resolve() if name else path
        if not dest.exists():
            fail(path, f"broken link: {target}")
        elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
            fail(path, f"broken anchor: {target}")


def check_code(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for lang, body in re.findall(r"^```(\w+)[^\n]*\n(.*?)^```", text, re.S | re.M):
        try:
            if lang == "python":
                ast.parse(body)
            elif lang == "json":
                json.loads(body)
            elif lang == "toml":
                tomllib.loads(body)
        except (SyntaxError, ValueError) as exc:
            fail(path, f"{lang} block does not parse: {exc}")


def check_twins() -> None:
    """docs/ko and docs/en must have the same pages with the same code."""
    ko, en = ({p.relative_to(ROOT / "docs" / lang): p for p in (ROOT / "docs" / lang).rglob("*.md")} for lang in ("ko", "en"))
    for name in sorted(ko.keys() ^ en.keys()):
        errors.append(f"docs/*/{name}: exists in only one language")
    fences = re.compile(r"^```\w*\n.*?^```", re.S | re.M)
    for name in ko.keys() & en.keys():
        if fences.findall(ko[name].read_text(encoding="utf-8")) != fences.findall(en[name].read_text(encoding="utf-8")):
            fail(ko[name], "code blocks differ from the English page")


def check_retired(path: Path) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    if re.search(r"https://router\.pleum\.ai/v1", text):
        fail(path, "uses the retired API host router.pleum.ai/v1")
    if re.search(r"plm_(?!x{16}|invalid)[A-Za-z0-9]{12,}", text):
        fail(path, "contains something that looks like a real API key")


def fetch(url: str) -> tuple[int, bytes]:
    request = urllib.request.Request(url, headers={"User-Agent": "guide-link-check"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, b""
    except OSError:
        return 0, b""


# Model ids appear as "model": "x", model="x", --model x and so on.
MODEL = re.compile(
    r"""(?:["']?\bmodel["']?\s*[:=]\s*["']|--model[ =]|\bMODEL\s*=\s*["']|OPENAI_MODEL=)([A-Za-z0-9][\w./:@\[\]-]*)"""
)
PREFIX = re.compile(r"^(openai|anthropic|google|pleum)/")
NOT_MODELS = {"AUTODETECT", "MODEL_ID", "pleum"}


def check_online() -> None:
    status, body = fetch("https://apirouter.pleum.ai/v1/models")
    if status != 200:
        errors.append(f"model catalog returned {status}")
        return
    ids = {m["id"] for m in json.loads(body)["data"]}
    for path in FILES:
        if path.suffix not in {".md", ".py", ".mjs", ".sh", ".json", ".toml", ".yaml", ".yml"} or "scripts" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        found = set(MODEL.findall(text))
        if path.suffix in {".yaml", ".yml"}:
            found |= set(re.findall(r"^\s*-?\s*model:\s*([\w./:@-]+)\s*$", text, re.M))
        for raw in found:
            model = re.sub(r"\[1m\]$", "", raw).split("@")[0]
            # policy/<slug> and orch/<slug> are the reader's own routing policies; "pleum/<ID>" is a placeholder.
            skip = raw.startswith(("policy/", "orch/")) or raw.endswith("/") or raw in NOT_MODELS
            if skip or {model, PREFIX.sub("", model), model.split(":")[0]} & ids:
                continue
            fail(path, f"model id not in the live catalog: {raw}")

    links: dict[str, Path] = {}
    for path in MD:
        for url in re.findall(r"\]\((https?://[^)\s]+)\)", path.read_text(encoding="utf-8")):
            links.setdefault(url.split("#")[0], path)
    urls = [u for u in links if "img.shields.io" not in u and "npmjs.com" not in u]
    with ThreadPoolExecutor(8) as pool:
        for url, (status, _) in zip(urls, pool.map(fetch, urls)):
            # Other sites may block bots or be down; only a definite "gone" is an error there.
            if status in (404, 410) or ("pleum.ai" in url and status != 200):
                fail(links[url], f"link returned {status}: {url}")


assert slug("🤖 Terminal / CLI agents") == "-terminal--cli-agents"
assert slug("`GET /v1/models` 필드") == "get-v1models-필드"

for md in MD:
    check_links(md)
    check_code(md)
for file in FILES:
    check_retired(file)
check_twins()
if "--online" in sys.argv:
    check_online()

print("\n".join(sorted(errors)) or f"OK: {len(MD)} Markdown files")
sys.exit(bool(errors))
