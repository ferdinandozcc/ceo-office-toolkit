"""Checks the published page, which is a single hand-written HTML file with no build step.

  python tools/check_page.py

It fails if a local file the page points at is missing, if the link preview image is missing or not 1200x630, if an
inline script doesn't parse (needs Node), or if the page stops saying that its data is fictional.
"""
from __future__ import annotations

import re
import struct
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
PAGE = DOCS / "index.html"


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.local: list[str] = []
        self.meta: dict[str, str] = {}
        self.scripts: list[str] = []
        self._script: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: v or "" for k, v in attrs}
        for key in ("src", "href"):
            ref = a.get(key, "")
            if ref and not re.match(r"^(https?:|data:|mailto:|#|//)", ref):
                self.local.append(ref.split("#")[0].split("?")[0])
        if tag == "meta" and (a.get("property") or a.get("name")):
            self.meta[a.get("property") or a["name"]] = a.get("content", "")
        if tag == "script" and not a.get("src") and a.get("type", "text/javascript") in ("text/javascript", "module"):
            self._script = []

    def handle_data(self, data: str) -> None:
        if self._script is not None:
            self._script.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._script is not None:
            self.scripts.append("".join(self._script))
            self._script = None


def png_size(path: Path) -> tuple[int, int]:
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path.name} is not a PNG")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def problems() -> list[str]:
    text = PAGE.read_text(encoding="utf-8")
    page = Page()
    page.feed(text)
    found = [f"missing file: {ref}" for ref in sorted(set(page.local)) if ref and not (DOCS / ref).exists()]
    image = page.meta.get("og:image", "")
    if not image.startswith("https://"):
        found.append("og:image must be an absolute https URL")
    else:
        preview = DOCS / image.rsplit("/", 1)[-1]
        if not preview.exists():
            found.append(f"og:image points at {preview.name}, which is not in docs/")
        elif png_size(preview) != (1200, 630):
            found.append(f"{preview.name} is {png_size(preview)}, not 1200x630")
    for key in ("og:title", "og:description", "twitter:card"):
        if not page.meta.get(key):
            found.append(f"missing meta tag: {key}")
    if "fictional" not in text.lower():
        found.append("the page no longer says its data is fictional")
    for i, code in enumerate(page.scripts, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(code)
        run = subprocess.run(["node", "--check", f.name], capture_output=True, text=True, check=False)
        if run.returncode:
            why = next((ln for ln in run.stderr.splitlines() if "Error" in ln), "syntax error")
            found.append(f"inline script {i} does not parse: {why.strip()}")
    return found


if __name__ == "__main__":
    issues = problems()
    for issue in issues:
        print("FAIL", issue)
    if not issues:
        print(f"{PAGE.relative_to(PAGE.parent.parent)} is fine: local files, link preview, scripts and the fictional-data notice")
    sys.exit(1 if issues else 0)
