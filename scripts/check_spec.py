#!/usr/bin/env python3
"""Check the integrity of the published Clue Codec specification document."""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import unicodedata
from pathlib import Path


REQUIRED_STATUS = (
    "规范状态：`draft / documented`",
    "实现状态：尚未实现 linter、状态机或互操作测试",
    "证据状态：尚未完成等任务、等预算 benchmark",
)

REQUIRED_TYPES = (
    "Atom",
    "Entity",
    "CalibrationProfile",
    "DecisionPolicy",
    "EvidenceRef",
    "Evidence",
    "Constraint",
    "StateOp",
    "Gap",
    "Verdict",
)

REQUIRED_ERRORS = (
    "UNSUPPORTED_VERSION",
    "NON_CANONICAL",
    "UNDEFINED_ATOM",
    "UNDEFINED_ENTITY",
    "UNDEFINED_PROFILE",
    "UNDEFINED_POLICY",
    "UNDEFINED_REF",
    "PATCH_DUPLICATE",
    "PATCH_ID_COLLISION",
    "STALE_BASE",
    "BASE_MISSING",
    "RESULT_HASH_MISMATCH",
    "RECORD_CONFLICT",
    "INVALID_SCORE_PROFILE",
    "DEPENDENCY_CONFLICT",
    "VERDICT_POLICY_MISMATCH",
    "POINTER_UNREACHABLE",
    "POINTER_ACCESS_DENIED",
    "CONTENT_HASH_MISMATCH",
    "SELECTOR_NOT_FOUND",
)

REQUIRED_EBNF = (
    "packet          = version LF header LF patch LF",
    'version         = "CC/0.2" ;',
    "state_verb      = \"set\" | \"add\" | \"remove\" ;",
    'verdict_value   = "0" | "1" | "bot" ;',
    "qstr            = canonical JSON string ;",
)


class SpecError(ValueError):
    """Raised when the Markdown specification fails an integrity check."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SpecError(message)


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
    require(text.startswith("# 线索压缩方案（Clue Codec）v0.2\n"), "wrong title/version")
    require(not re.search(r"(?i)\b(?:TODO|TBD|FIXME)\b", text), "placeholder found")

    for marker in REQUIRED_STATUS:
        require(marker in text, f"missing status marker: {marker}")
    for type_name in REQUIRED_TYPES:
        require(f"`{type_name}`" in text, f"missing semantic type: {type_name}")
    for error_name in REQUIRED_ERRORS:
        require(f"`{error_name}`" in text, f"missing error code: {error_name}")
    for production in REQUIRED_EBNF:
        require(production in text, f"missing EBNF production: {production}")

    numbered_sections = [
        int(match.group(1))
        for match in re.finditer(r"(?m)^## ([1-9]|1[0-8])\. ", text)
    ]
    require(numbered_sections == list(range(1, 19)), "sections 1..18 are incomplete")

    fence_count = len(re.findall(r"(?m)^```", text))
    require(fence_count > 0 and fence_count % 2 == 0, "unbalanced code fences")
    require(text.count("CC/0.2") >= 4, "missing packet profile/examples")
    require("CC → H → P → A → N → K → Y → R → E → C → S → G → D → Z" in text,
            "missing canonical record order")
    require("v0.2 **没有规范化二进制定长包**" in text, "missing L2 boundary")
    require("HUMAN/STATE" in text, "missing host isolation boundary")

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
