"""Validate skill packaging; this does not evaluate writing quality."""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


def validate(root):
    root = Path(root).resolve()
    errors = []
    for relative in ("SKILL.md", "LICENSE", "NOTICE", "agents/openai.yaml"):
        if not (root / relative).is_file():
            errors.append(f"Missing required file: {relative}")
    if errors:
        return errors

    text = (root / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
    if not match:
        return ["SKILL.md must start with YAML frontmatter."]
    try:
        frontmatter = yaml.safe_load(match.group(1))
        metadata = yaml.safe_load((root / "agents/openai.yaml").read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        return [f"Invalid YAML: {error}"]
    if not isinstance(frontmatter, dict) or not isinstance(metadata, dict):
        return ["Skill frontmatter and agent metadata must be YAML mappings."]

    name = frontmatter.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("Skill name must be lowercase hyphen-case, up to 64 characters.")
    description = frontmatter.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append("Skill description must contain 1 to 1024 characters.")

    interface = metadata.get("interface")
    if not isinstance(interface, dict):
        errors.append("Agent metadata must contain an interface mapping.")
    else:
        for field in ("display_name", "short_description", "default_prompt"):
            if not isinstance(interface.get(field), str) or not interface[field].strip():
                errors.append(f"Missing interface field: {field}")
        short = interface.get("short_description", "")
        if isinstance(short, str) and not 25 <= len(short) <= 64:
            errors.append("Interface short description must contain 25 to 64 characters.")
        prompt = interface.get("default_prompt", "")
        if isinstance(name, str) and isinstance(prompt, str) and f"${name}" not in prompt:
            errors.append("Default prompt must invoke the declared skill name.")

    for path in sorted(root.rglob("*.md")):
        if any(part in {".git", ".venv", "__pycache__"} for part in path.relative_to(root).parts):
            continue
        content = path.read_text(encoding="utf-8")
        if re.search(r"^\s*\[TODO:[^\n]*\]\s*$", content, re.M):
            errors.append(f"Unfinished scaffold in {path.relative_to(root)}")
        # shortcut: Inline Markdown links only; add a parser if reference-style links are introduced.
        for link in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", content):
            parsed = urlsplit(link)
            if parsed.scheme or link.startswith(("#", "//")):
                continue
            target = (path.parent / unquote(parsed.path)).resolve()
            if not target.is_relative_to(root):
                errors.append(f"Link escapes the skill directory in {path.relative_to(root)}: {link}")
            elif not target.exists():
                errors.append(f"Broken local link in {path.relative_to(root)}: {link}")
    return errors


if __name__ == "__main__":
    repository = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    problems = validate(repository)
    if problems:
        print("\n".join(f"ERROR: {problem}" for problem in problems), file=sys.stderr)
        sys.exit(1)
    print("Validation passed: skill metadata, distribution files, and local documentation links.")
