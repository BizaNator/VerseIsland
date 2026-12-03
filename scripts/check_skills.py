#!/usr/bin/env python3
"""Validate skills/<id>/SKILL.md against skills.json.

Stdlib only. Checks YAML frontmatter, index membership, a line cap,
generic secret and private-path patterns, and py_compile on skill scripts.

Optional comma-separated phrases in the SKILLS_BANNED_EXTRA environment
variable are also banned. An unset or empty value adds nothing.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
INDEX_PATH = ROOT / "skills.json"
MAX_LINES = 300

# Generic blocks only. Project-specific phrases belong in SKILLS_BANNED_EXTRA,
# not in this file.
BANNED_SUBSTRINGS = (
    "get_skill(",
    "_PORTAL_KEY",
    "API_KEY=",
    "Bearer ",
)

# Local part, then a domain with a dot. example.com (and its subdomains)
# are the documentation exception.
EMAIL_RE = re.compile(
    r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})(?![A-Za-z0-9.-])"
)

# C:\Users\<name>, including extra backslashes as stored in source text.
WINDOWS_PROFILE_RE = re.compile(r"C:\\+Users\\+[^\s\\/\"']+", re.IGNORECASE)

# verse-authoring is published CC BY 4.0 text and stays byte-for-byte.
# It predates the YAML frontmatter convention, so a missing block is
# allowed. Frontmatter is still checked if it is ever added.
FROZEN_NO_FRONTMATTER = frozenset({"verse-authoring"})

SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
# guide_slug is optional. Leave it off when there is no public guide,
# so nothing builds a guide URL from the skill id.
INDEX_KEYS = ("id", "title", "uefnmcp", "version")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Return simple top-of-file YAML scalars, or None when the fence is absent."""
    if text.startswith("---\r\n"):
        rest = text[5:]
        newline = "\r\n"
    elif text.startswith("---\n"):
        rest = text[4:]
        newline = "\n"
    else:
        return None
    end = rest.find(newline + "---")
    if end == -1:
        return None
    after = rest[end + len(newline) + 3 :]
    if after and not after.startswith(("\n", "\r")):
        return None
    data: dict[str, str] = {}
    for raw in rest[:end].splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            return None
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    return data


def skill_dirs() -> dict[str, Path]:
    if not SKILLS_DIR.is_dir():
        return {}
    return {
        path.name: path
        for path in sorted(SKILLS_DIR.iterdir())
        if path.is_dir() and not path.name.startswith(".")
    }


def line_count(text: str) -> int:
    if text == "":
        return 0
    return len(text.splitlines())


def extra_banned() -> list[str]:
    """Phrases from SKILLS_BANNED_EXTRA. Missing or blank means none."""
    raw = os.environ.get("SKILLS_BANNED_EXTRA", "")
    return [part.strip() for part in raw.split(",") if part.strip()]


def _example_domain(domain: str) -> bool:
    host = domain.lower().rstrip(".")
    return host == "example.com" or host.endswith(".example.com")


def check_banned(rel: str, text: str, errors: list[str]) -> None:
    for phrase in BANNED_SUBSTRINGS:
        if phrase in text:
            errors.append(f"{rel}: banned phrase {phrase!r}")
    for match in EMAIL_RE.finditer(text):
        if _example_domain(match.group(1)):
            continue
        errors.append(f"{rel}: email address {match.group(0)!r}")
    for match in WINDOWS_PROFILE_RE.finditer(text):
        errors.append(f"{rel}: Windows user-profile path {match.group(0)!r}")
    # Do not print extra phrases. They may be private and this log is public.
    for phrase in extra_banned():
        if phrase and phrase in text:
            errors.append(f"{rel}: matches SKILLS_BANNED_EXTRA")
            break


def compile_scripts(folder: Path, errors: list[str]) -> None:
    scripts = folder / "scripts"
    if not scripts.is_dir():
        return
    py_files = sorted(path for path in scripts.glob("*.py") if path.is_file())
    if not py_files:
        return
    with tempfile.TemporaryDirectory() as tmp:
        env = os.environ.copy()
        env["PYTHONPYCACHEPREFIX"] = tmp
        for path in py_files:
            rel = path.relative_to(ROOT).as_posix()
            result = subprocess.run(
                [sys.executable, "-m", "py_compile", str(path)],
                env=env,
                capture_output=True,
                text=True,
            )
            if result.returncode != 0:
                detail = (result.stderr or result.stdout).strip()
                errors.append(f"{rel}: py_compile failed: {detail}")


def load_index(errors: list[str]) -> dict[str, dict]:
    if not INDEX_PATH.is_file():
        errors.append("skills.json: missing")
        return {}
    try:
        index = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"skills.json: invalid JSON ({exc})")
        return {}
    if not isinstance(index, list):
        errors.append("skills.json: must be an array")
        return {}

    by_id: dict[str, dict] = {}
    for i, entry in enumerate(index):
        where = f"skills.json[{i}]"
        if not isinstance(entry, dict):
            errors.append(f"{where}: must be an object")
            continue
        missing = [key for key in INDEX_KEYS if key not in entry]
        if missing:
            errors.append(f"{where}: missing {', '.join(missing)}")
            continue
        skill_id = entry["id"]
        if not isinstance(skill_id, str) or not skill_id:
            errors.append(f"{where}: id must be a non-empty string")
            continue
        if skill_id in by_id:
            errors.append(f"{where}: duplicate id {skill_id!r}")
            continue
        if not isinstance(entry["title"], str) or not entry["title"].strip():
            errors.append(f"{where}: title must be a non-empty string")
        if "guide_slug" in entry:
            slug = entry["guide_slug"]
            if not isinstance(slug, str) or not slug.strip():
                errors.append(
                    f"{where}: guide_slug, when present, must be a non-empty string"
                )
        if not isinstance(entry["uefnmcp"], bool):
            errors.append(f"{where}: uefnmcp must be a boolean")
        version = entry["version"]
        if not isinstance(version, str) or SEMVER.fullmatch(version) is None:
            errors.append(f"{where}: version must be semver (major.minor.patch)")
        by_id[skill_id] = entry
    return by_id


def check_skill(skill_id: str, folder: Path, errors: list[str]) -> None:
    skill_md = folder / "SKILL.md"
    rel = f"skills/{skill_id}/SKILL.md"
    if not skill_md.is_file():
        errors.append(f"{rel}: missing")
        return
    text = skill_md.read_text(encoding="utf-8")
    count = line_count(text)
    if count > MAX_LINES:
        errors.append(f"{rel}: {count} lines exceeds the {MAX_LINES} line cap")
    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        if skill_id not in FROZEN_NO_FRONTMATTER:
            errors.append(f"{rel}: missing YAML frontmatter with name and description")
    else:
        name = frontmatter.get("name", "")
        description = frontmatter.get("description", "")
        if name != skill_id:
            errors.append(f"{rel}: frontmatter name {name!r} != folder id {skill_id!r}")
        if not description.strip():
            errors.append(f"{rel}: frontmatter description is empty")
    check_banned(rel, text, errors)

    scripts = folder / "scripts"
    if scripts.is_dir():
        for path in sorted(scripts.rglob("*")):
            if path.is_file() and path.suffix in {".py", ".md", ".txt", ".json"}:
                check_banned(
                    path.relative_to(ROOT).as_posix(),
                    path.read_text(encoding="utf-8"),
                    errors,
                )
    compile_scripts(folder, errors)


def main() -> int:
    errors: list[str] = []
    by_id = load_index(errors)
    folders = skill_dirs()

    for skill_id in sorted(set(folders) - set(by_id)):
        errors.append(f"skills/{skill_id}: folder is not listed in skills.json")
    for skill_id in sorted(set(by_id) - set(folders)):
        errors.append(f"skills.json: {skill_id!r} has no skills/{skill_id}/ folder")

    for skill_id, folder in folders.items():
        check_skill(skill_id, folder, errors)

    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1

    print(
        f"ok: {len(folders)} skill(s); index, frontmatter, "
        f"{MAX_LINES}-line cap, banned phrases, and py_compile passed"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
