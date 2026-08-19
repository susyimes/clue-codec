#!/usr/bin/env python3
"""Check the LAIN-agreement specification document and lint embedded examples."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import unicodedata
from pathlib import Path


TITLE = "# LAIN-agreement v0.1（铃音的记忆写入协议）\n"

REQUIRED_MARKERS = (
    "> 状态：`draft`",
    "碎片化",
    "线索性",
    "通用符号化",
    "高压缩",
    "大致反解",
    "检索联网",
    "严格模式",
)

TYPE_SYMBOL_ROWS = (
    "| `!` |",
    "| `.` |",
    "| `>` |",
    "| `+` |",
    "| `-` |",
    "| `?` |",
    "| `~` |",
    "| `=` |",
    "| `^` |",
)

LEVEL_ROWS = ("| L0 |", "| L1 |", "| L2 |", "| L3 |")

FRAGMENT_LINE = re.compile(r"^(?:L/0\.1(?: |$)|[!.>+\-?~=^] \S)")


class SpecError(ValueError):
    """Raised when the specification fails an integrity check."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SpecError(message)


def lint_lain_blocks(text: str) -> int:
    """Validate every ```lain fenced example; return the number of blocks."""
    blocks = 0
    in_fence = False
    fence_info = ""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.startswith("```"):
            if in_fence:
                in_fence = False
            else:
                in_fence = True
                fence_info = line[3:].strip()
                if fence_info == "lain":
                    blocks += 1
            continue
        if in_fence and fence_info == "lain" and line.strip():
            require("\t" not in line, f"line {lineno}: tab inside lain example")
            require(
                FRAGMENT_LINE.match(line) is not None,
                f"line {lineno}: invalid fragment line: {line!r}",
            )
    require(not in_fence, "unclosed code fence")
    return blocks


def check(path: Path) -> tuple[int, int, str]:
    data = path.read_bytes()
    require(not data.startswith(b"\xef\xbb\xbf"), "UTF-8 BOM is forbidden")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SpecError("document is not valid UTF-8") from exc

    require("\r" not in text, "line endings must be LF")
    require(text.endswith("\n"), "document must end with LF")
    require(text == unicodedata.normalize("NFC", text), "document must be NFC")
    require(text.startswith(TITLE), "wrong title/version")
    require(not re.search(r"(?i)\b(?:TODO|TBD|FIXME)\b", text), "placeholder found")

    sections = [int(m.group(1)) for m in re.finditer(r"(?m)^## (\d+)\. ", text)]
    require(sections == list(range(12)), "sections 0..11 are incomplete or out of order")
    require("\n## 最短规格\n" in text, "missing final one-line spec")

    for marker in REQUIRED_MARKERS:
        require(marker in text, f"missing marker: {marker}")
    for row in TYPE_SYMBOL_ROWS:
        require(row in text, f"missing type symbol row: {row}")
    for row in LEVEL_ROWS:
        require(row in text, f"missing decode level row: {row}")

    lain_blocks = lint_lain_blocks(text)
    require(lain_blocks >= 3, "need at least 3 lain examples")

    digest = hashlib.sha256(data).hexdigest()
    return len(text.splitlines()), len(data), digest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("spec", type=Path)
    args = parser.parse_args()
    try:
        line_count, byte_count, digest = check(args.spec)
    except (OSError, SpecError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 1
    print(f"VALID {args.spec}")
    print(f"lines={line_count}")
    print(f"bytes={byte_count}")
    print(f"sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
