#!/usr/bin/env python3
"""Offline checks for this repository, not a general YAML/Markdown/security parser.

Frontmatter accepts string scalars (plain or JSON double quoted), and an optional
metadata map of string scalars. Other YAML constructs fail closed. Internal links
support inline links, explicit reference links, headings, and explicit HTML ids;
fenced code is excluded. Secret checks are heuristics, not a security guarantee.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

SKILL = Path("skills/patchtato/SKILL.md")
REQUIRED = (
    "README.md", "LICENSE", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md",
    "docs/research.md", "docs/compatibility.md", "docs/methodology.md",
    "docs/benchmarks.md", "docs/launch.md", "examples/before-after.md",
    "evals/README.md", "evals/cases.json", "evals/schemas/case.schema.json",
    "scripts/evaluate.py", ".github/workflows/validate.yml",
    "skills/patchtato/LICENSE",
    "assets/slopmop.svg", "docs/branding.md", "docs/naming-review.md",
    "docs/specification.md",
    "docs/usage.md", "docs/behavior-results.md", "docs/installation-check.md",
)
EXCLUDED = {".git", "graft", ".local", "__pycache__", ".venv", "node_modules", ".pytest_cache"}
TEXT_SUFFIXES = {".md", ".txt", ".py", ".json", ".jsonl", ".yml", ".yaml", ".sql", ".html", ".tsx", ".ts", ".js", ".jsx", ".cjs", ".mjs", ".css", ".svg", ".patch", ".diff", ".sh", ".ps1", ".toml", ".ini"}
CORE_LINES = 250
CORE_BYTES = 16000
REFERENCE_BYTES = 20000
TOTAL_BYTES = 100000
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SECRET_PATTERNS = (
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("credential assignment", re.compile(r'''(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\s*[:=]\s*["'][A-Za-z0-9+/=_-]{24,}["']''')),
)


def scalar(value: str) -> str:
    """Parse the intentionally small string-only YAML subset used here."""
    if not value:
        raise ValueError("empty scalar")
    if value.startswith('"'):
        try:
            result = json.loads(value)
        except json.JSONDecodeError as exc:
            raise ValueError("invalid double-quoted scalar") from exc
        if not isinstance(result, str):
            raise ValueError("scalar must be a string")
        return result
    if (value[0] in "'|>&*!{[?%@`#" or ":" in value or " #" in value
            or re.match(r"[-?]\s", value)
            or value.lower() in {"true", "false", "yes", "no", "on", "off", "null", "~", ".nan", ".inf", "-.inf", "+.inf"}
            or re.fullmatch(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[-+]?\d+)?", value, re.I)):
        raise ValueError("unsupported YAML scalar; use a JSON double-quoted string")
    return value


def parse_frontmatter(text: str) -> tuple[dict, str]:
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("frontmatter must start with --- on the first line")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("missing closing frontmatter delimiter") from exc
    data: dict = {}
    in_metadata = False
    for number, line in enumerate(lines[1:end], 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        nested = re.fullmatch(r"  ([A-Za-z0-9_-]+): (.+)", line)
        if nested and in_metadata:
            key, value = nested.groups()
            if key in data["metadata"]:
                raise ValueError(f"line {number}: duplicate metadata key")
            data["metadata"][key] = scalar(value)
            continue
        match = re.fullmatch(r"([a-z][a-z-]*):(?: (.*))?", line)
        if not match:
            raise ValueError(f"line {number}: unsupported YAML syntax")
        key, value = match.groups()
        if key not in FIELDS:
            raise ValueError(f"line {number}: unsupported frontmatter field {key}")
        if key in data:
            raise ValueError(f"line {number}: duplicate field {key}")
        in_metadata = key == "metadata"
        if in_metadata:
            if value:
                raise ValueError("metadata must be an indented string map")
            data[key] = {}
        else:
            data[key] = scalar(value or "")
    if "metadata" in data and not data["metadata"]:
        raise ValueError("metadata must contain at least one string entry")
    return data, "\n".join(lines[end + 1:])


def validate_skill(path: Path) -> list[str]:
    try:
        data, body = parse_frontmatter(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        return [f"{path.name}: {exc}"]
    errors = []
    name = data.get("name", "")
    if not isinstance(name, str) or not 1 <= len(name) <= 64 or not NAME.fullmatch(name):
        errors.append("skill name must be 1-64 lowercase alphanumerics with single internal hyphens")
    elif name != path.parent.name:
        errors.append("skill name must match its directory")
    for field, limit in (("description", 1024), ("compatibility", 500)):
        if field == "description" or field in data:
            value = data.get(field, "")
            if not isinstance(value, str) or not value.strip() or len(value) > limit:
                errors.append(f"{field} must be a non-empty string of at most {limit} characters")
    if not body.strip():
        errors.append("skill instructions are empty")
    return errors


def repository_files(root: Path) -> tuple[list[Path], list[str]]:
    files, errors = [], []
    for directory, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED)
        for name in list(dirs) + sorted(names):
            path = Path(directory) / name
            if path.is_symlink():
                errors.append(f"{path.relative_to(root)}: symlinks are not published by this package")
                if name in dirs:
                    dirs.remove(name)
            elif path.is_file():
                files.append(path)
    return files, errors


def without_fences(text: str) -> str:
    result, fence, length = [], None, 0
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if match:
            mark = match.group(1)
            if fence is None:
                fence, length = mark[0], len(mark)
            elif mark[0] == fence and len(mark) >= length:
                fence = None
            result.append("")
        else:
            result.append(line if fence is None else "")
    return "\n".join(result)


def anchors(text: str) -> set[str]:
    values, counts = set(), {}
    clean = without_fences(text)
    for heading in re.findall(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?$", clean, re.M):
        heading = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", heading)
        base = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = counts.get(base, 0)
        values.add(base if count == 0 else f"{base}-{count}")
        counts[base] = count + 1
    values.update(re.findall(r'''\b(?:id|name)=["']([^"']+)["']''', clean))
    return values


def markdown_targets(text: str) -> tuple[list[str], list[str]]:
    clean = re.sub(r"`+[^`\n]*`+", "", without_fences(text))
    definitions = {}
    for label, target in re.findall(r'^ {0,3}\[([^\]]+)\]:\s*(<[^>]+>|\S+)', clean, re.M):
        definitions[label.casefold()] = target.strip("<>")
    targets = [a or b for a, b in re.findall(r'!?\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))(?:\s+["\'][^\n]*?["\'])?\s*\)', clean)]
    errors = []
    for label, reference in re.findall(r'\[([^\]\n]+)\]\[([^\]\n]*)\]', clean):
        key = (reference or label).casefold()
        if key not in definitions:
            errors.append(f"undefined Markdown link reference: {key}")
        else:
            targets.append(definitions[key])
    targets.extend(definitions.values())
    return targets, errors


def check_links(path: Path, root: Path, text: str) -> list[str]:
    targets, errors = markdown_targets(text)
    for target in targets:
        try:
            parts = urlsplit(target)
        except ValueError:
            errors.append("invalid link target")
            continue
        if parts.scheme in {"https", "http", "mailto"}:
            continue
        if parts.scheme or parts.netloc or "\\" in target or parts.path.startswith("/"):
            errors.append(f"non-portable link target: {target}")
            continue
        destination = (path.parent / unquote(parts.path)).resolve() if parts.path else path.resolve()
        if not destination.is_relative_to(root.resolve()):
            errors.append(f"link escapes repository: {target}")
        elif not destination.exists():
            errors.append(f"missing link target: {target}")
        elif parts.fragment and destination.suffix.lower() == ".md":
            try:
                known = anchors(destination.read_text(encoding="utf-8"))
            except (OSError, UnicodeError):
                errors.append(f"unreadable link target: {target}")
                continue
            if unquote(parts.fragment) not in known:
                errors.append(f"missing Markdown anchor: {target}")
    return errors


def secret_findings(text: str) -> list[str]:
    findings = []
    for label, pattern in SECRET_PATTERNS:
        for match in pattern.finditer(text):
            line = text.count("\n", 0, match.start()) + 1
            findings.append(f"possible {label} at line {line}; inspect locally (value redacted)")
    return findings


def footprint(root: Path) -> dict:
    entries = []
    skill_root = root / SKILL.parent
    if skill_root.exists():
        for path in sorted(skill_root.rglob("*.md")):
            if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
                continue
            text = path.read_text(encoding="utf-8")
            entries.append({"path": path.relative_to(root).as_posix(), "bytes": len(text.encode("utf-8")),
                            "lines": len(text.splitlines()), "words": len(text.split())})
    return {"files": entries, "total_bytes": sum(item["bytes"] for item in entries),
            "note": "UTF-8 bytes, splitlines() lines and whitespace-separated words; no token estimate."}


def validate_repository(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for relative in (*REQUIRED, SKILL.as_posix()):
        path = root / relative
        if not path.resolve().is_relative_to(root):
            errors.append(f"required file escapes repository: {relative}")
        elif not path.is_file():
            errors.append(f"missing required file: {relative}")
        elif path.stat().st_size == 0:
            errors.append(f"empty required file: {relative}")
    if (root / SKILL).is_file() and (root / SKILL).resolve().is_relative_to(root):
        errors.extend(validate_skill(root / SKILL))
    try:
        if (root / "LICENSE").read_text(encoding="utf-8") != (root / SKILL.parent / "LICENSE").read_text(encoding="utf-8"):
            errors.append("installed skill LICENSE must match repository LICENSE")
    except (OSError, UnicodeError):
        pass  # Missing or unreadable files are reported by other repository checks.
    files, file_errors = repository_files(root)
    errors.extend(file_errors)
    for path in files:
        relative = path.relative_to(root).as_posix()
        if (path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example")
                or path.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}):
            errors.append(f"sensitive file type must not be published: {relative}")
        if (path.suffix.lower() not in TEXT_SUFFIXES and not path.name.startswith(".env")
                and path.name not in {"LICENSE", ".gitignore", ".gitattributes"}):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"cannot read text file {relative}: {type(exc).__name__}")
            continue
        errors.extend(f"{relative}: {error}" for error in secret_findings(text))
        if path.suffix.lower() == ".md":
            boundary = root / SKILL.parent if path.is_relative_to(root / SKILL.parent) else root
            errors.extend(f"{relative}: {error}" for error in check_links(path, boundary, text))
    try:
        size = footprint(root)
        for item in size["files"]:
            if item["path"] == SKILL.as_posix():
                if item["lines"] > CORE_LINES or item["bytes"] > CORE_BYTES:
                    errors.append(f"core instruction budget exceeded ({CORE_LINES} lines / {CORE_BYTES} bytes)")
            elif item["bytes"] > REFERENCE_BYTES:
                errors.append(f"reference instruction budget exceeded: {item['path']}")
        if size["total_bytes"] > TOTAL_BYTES:
            errors.append(f"total instruction budget exceeded ({TOTAL_BYTES} bytes)")
    except (OSError, UnicodeError) as exc:
        errors.append(f"cannot measure instruction footprint: {type(exc).__name__}")
    try:
        from scripts.evaluate import load_cases, read_json, summarize
    except ModuleNotFoundError:
        try:
            from evaluate import load_cases, read_json, summarize
        except ModuleNotFoundError:
            load_cases = None
    if load_cases is None:
        errors.append("evaluation validator unavailable: scripts/evaluate.py")
    else:
        try:
            cases = load_cases(root)
            for record in sorted((root / "evals/results").rglob("run.json")):
                try:
                    summarize(read_json(record), cases, record.parent)
                except (OSError, UnicodeError, ValueError, TypeError, KeyError) as exc:
                    errors.append(f"evaluation result {record.relative_to(root)}: {exc}")
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"evaluation cases: {exc}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--footprint", action="store_true", help="print measured instruction sizes as JSON")
    args = parser.parse_args(argv)
    errors = validate_repository(args.root)
    if args.footprint:
        try:
            print(json.dumps(footprint(args.root.resolve()), indent=2))
        except (OSError, UnicodeError):
            pass  # validate_repository already reports the measurement failure.
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        print(f"Validation failed: {len(errors)} finding(s).", file=sys.stderr)
        return 1
    print("Repository structure, links, cases, budgets and secret heuristics passed.")
    print("This is structural validation; agent behavior and external URLs are not verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
