#!/usr/bin/env python3
"""用法: python3 check_claims.py <目录>

检查目录里的 claims.json：每条说法的 quote 必须能在对应原文里逐字找到，
且 quote 里至少有一个数字。全部通过退出码 0，否则非 0。
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

# 弯引号、各种破折号/减号，归一后便于对照
_QUOTE_MAP = str.maketrans({
    "\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'",
    "\u00ab": '"', "\u00bb": '"', "\u300c": '"', "\u300d": '"',
    "\u300e": '"', "\u300f": '"', "\uff02": '"', "\uff07": "'",
    "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2013": "-",
    "\u2014": "-", "\u2015": "-", "\u2212": "-", "\uff0d": "-",
    "\u00ad": "",  # soft hyphen
    "\u200b": "", "\u200c": "", "\u200d": "", "\ufeff": "",
})

# PDF 常见：单词在行末被连字符切开，如 exam-\nple
_PDF_HYPHEN = re.compile(r"-\s*\n\s*")
_WHITESPACE = re.compile(r"\s+")
_HAS_DIGIT = re.compile(r"\d")


def normalize(text: str) -> str:
    """归一化空白、全半角、大小写、弯引号，并拼回 PDF 连字符断行。"""
    if text is None:
        return ""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = _PDF_HYPHEN.sub("", text)
    text = unicodedata.normalize("NFKC", text)
    text = text.translate(_QUOTE_MAP)
    text = _WHITESPACE.sub(" ", text).strip()
    return text.casefold()


def has_number(text: str) -> bool:
    return bool(_HAS_DIGIT.search(unicodedata.normalize("NFKC", text or "")))


def resolve_source(directory: Path, source: str) -> Path | None:
    """只允许目录内的文件名，禁止路径穿越。"""
    if not source or not isinstance(source, str):
        return None
    name = Path(source).name
    if name != source and Path(source).as_posix() != name:
        # 允许 "foo.txt"，不允许 "../foo.txt" 或 "a/b.txt"（source 就是目录里的文件名）
        # 如果只给了文件名则 name == source
        if "/" in source.replace("\\", "/") or source in (".", ".."):
            return None
    path = (directory / name).resolve()
    try:
        path.relative_to(directory.resolve())
    except ValueError:
        return None
    return path


def check_item(directory: Path, idx: int, item) -> tuple[bool, str]:
    prefix = f"{idx}."
    if not isinstance(item, dict):
        return False, f"{prefix} FAIL 条目不是对象"
    claim = item.get("claim", "")
    quote = item.get("quote")
    source = item.get("source")
    label = (claim or "").strip().replace("\n", " ")
    if len(label) > 60:
        label = label[:57] + "..."
    tag = f"{prefix} {label}" if label else prefix

    missing = [k for k in ("claim", "quote", "source") if k not in item]
    if missing:
        return False, f"{tag} FAIL 缺少字段: {', '.join(missing)}"
    if not isinstance(quote, str) or not quote.strip():
        return False, f"{tag} FAIL quote 为空"
    if not isinstance(source, str) or not source.strip():
        return False, f"{tag} FAIL source 为空"
    if not has_number(quote):
        return False, f"{tag} FAIL quote 里没有数字"

    path = resolve_source(directory, source)
    if path is None:
        return False, f"{tag} FAIL source 非法: {source!r}"
    if not path.is_file():
        return False, f"{tag} FAIL 找不到原文文件: {source}"

    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return False, f"{tag} FAIL 无法读取 {source}: {e}"

    if normalize(quote) not in normalize(text):
        return False, f"{tag} FAIL quote 在 {source} 中找不到"

    return True, f"{tag} PASS"


def load_claims(directory: Path) -> tuple[list | None, str | None]:
    path = directory / "claims.json"
    if not path.is_file():
        return None, "FAIL claims.json 缺失"
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as e:
        return None, f"FAIL 无法读取 claims.json: {e}"
    if not raw.strip():
        return None, "FAIL claims.json 为空"
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        return None, f"FAIL claims.json 不是合法 JSON: {e}"
    if not isinstance(data, list):
        return None, "FAIL claims.json 必须是列表"
    if len(data) == 0:
        return None, "FAIL claims.json 为空列表"
    return data, None


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print("用法: python3 check_claims.py <目录>", file=sys.stderr)
        return 2
    directory = Path(argv[1])
    if not directory.is_dir():
        print(f"FAIL 目录不存在: {directory}", file=sys.stderr)
        return 2

    items, err = load_claims(directory)
    if err:
        print(err)
        return 1

    all_ok = True
    for i, item in enumerate(items, 1):
        ok, line = check_item(directory, i, item)
        print(line)
        if not ok:
            all_ok = False
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
