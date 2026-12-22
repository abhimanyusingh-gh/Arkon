#!/usr/bin/env python3
"""Check distributable skill structure, reference routing, examples, and manifests."""

import ast
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/craft"
REFERENCES = SKILL / "references"
LINE_CAPS = {"verification.md": 110, "review.md": 70, "security.md": 75, "testing.md": 200, "partner.md": 80}
RULE_ID_SOURCES = ("verification.md", "review.md", "partner.md")
STACKS = "stacks"
STACK_LINE_CAP = 70
STACK_README_LINE_CAP = 60
CAREER_PLUGIN = ROOT / "plugins/career"
CAREER_SKILL = CAREER_PLUGIN / "skills/career"
CAREER_ENTRY_CAP = 90
CAREER_REFERENCE_CAP = 80
CAREER_PREFIX = "CAREER-"


def referenced_rule_ids(path):
    return set(re.findall(r"`([A-Z][A-Z-]*)`", path.read_text()))


def rule_is_defined(rule_id, references=REFERENCES):
    escaped = re.escape(rule_id)
    definition = re.compile(rf"\*\*{escaped}\s+[—-]|^## {escaped}\s+[—-]|^# {escaped}\s", re.M)
    return any(definition.search(path.read_text()) for path in references.rglob("*.md"))


def defined_rule_ids(path):
    matches = re.findall(r"\*\*([A-Z][A-Z-]*)\s+[—-]|^## ([A-Z][A-Z-]*)\s+[—-]", path.read_text(), re.M)
    return [first or second for first, second in matches]


def craft_career_id_errors(skill=SKILL):
    errors = []
    for path in sorted(skill.rglob("*.md")):
        ids = [*defined_rule_ids(path), *referenced_rule_ids(path)]
        if any(rule_id.startswith(CAREER_PREFIX) for rule_id in ids):
            errors.append(f"{path.relative_to(skill).as_posix()}: CAREER- rule IDs belong to the career plugin")
    return errors


def frontmatter_errors(entry, name, label="SKILL.md"):
    errors = []
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", entry, re.S)
    if not frontmatter:
        errors.append(f"{label}: missing YAML frontmatter")
    else:
        fields = dict(re.findall(r"^([a-z-]+): (.+)$", frontmatter[1], re.M))
        if fields.get("name") != name:
            errors.append(f"{label}: name must match the skill directory")
        description = fields.get("description", "")
        if not description or len(description) > 1024:
            errors.append(f"{label}: description must have 1–1024 characters")
        if ": " in description or description.startswith(("[", "{", "*", "&", "!")):
            errors.append(f"{label}: quote complex YAML description syntax")
    return errors


def career_errors(plugin=CAREER_PLUGIN, marketplace_path=ROOT / ".claude-plugin/marketplace.json"):
    errors = []
    skill = plugin / "skills/career"
    references = skill / "references"
    if not (skill / "SKILL.md").is_file():
        return ["career/SKILL.md: missing"]
    entry = (skill / "SKILL.md").read_text()
    errors.extend(frontmatter_errors(entry, "career", label="career/SKILL.md"))
    errors.extend(f"career/{message}" for message in routing_errors(entry, references))
    entry_lines = len(entry.splitlines())
    if entry_lines > CAREER_ENTRY_CAP:
        errors.append(f"career/SKILL.md: {entry_lines} lines exceeds the {CAREER_ENTRY_CAP}-line cap")
    for path in sorted(references.glob("*.md")):
        lines = len(path.read_text().splitlines())
        if lines > CAREER_REFERENCE_CAP:
            errors.append(f"career/references/{path.name}: {lines} lines exceeds the {CAREER_REFERENCE_CAP}-line cap")
    defined = []
    for path in sorted(skill.rglob("*.md")):
        relative = path.relative_to(skill).as_posix()
        for rule_id in sorted(referenced_rule_ids(path)):
            if not rule_is_defined(rule_id, skill):
                errors.append(f"career/{relative}: undefined rule ID {rule_id}")
        defined.extend(defined_rule_ids(path))
    for rule_id in sorted(set(defined)):
        if not rule_id.startswith(CAREER_PREFIX):
            errors.append(f"career: rule ID {rule_id} must start with {CAREER_PREFIX}")
        if defined.count(rule_id) > 1:
            errors.append(f"career: rule ID {rule_id} defined more than once")
    manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_text())
    if manifest.get("name") != "career":
        errors.append("career: plugin.json must name career")
    if not re.fullmatch(r"\d+\.\d+\.\d+", manifest.get("version", "")):
        errors.append("career: plugin version must be semantic major.minor.patch")
    marketplace = json.loads(marketplace_path.read_text())
    listed = [item for item in marketplace.get("plugins", []) if item.get("name") == "career"]
    if not listed:
        errors.append("career: marketplace has no career entry")
    else:
        if listed[0].get("source") != "./plugins/career":
            errors.append("career: marketplace source must be ./plugins/career")
        if listed[0].get("description") != manifest.get("description"):
            errors.append("career: marketplace and plugin descriptions differ")
    return errors


def is_linked(name, text):
    escaped = re.escape(name)
    link = rf"\]\((?:[^)\s#]*/)?{escaped}(?:#[^)\s]*)?\)"
    return re.search(rf"{link}|`(?:[^`\s]*/)?{escaped}`", text) is not None


def routing_errors(entry, references=REFERENCES):
    errors = []
    routed = set(re.findall(r"`references/([^`]+\.md)`", entry))
    actual = {path.relative_to(references).as_posix() for path in references.rglob("*.md")}
    for missing in sorted(routed - actual):
        errors.append(f"SKILL.md: missing reference {missing}")
    for orphan in sorted({path.name for path in references.glob("*.md")} - routed):
        errors.append(f"SKILL.md: reference has no trigger: {orphan}")
    for directory in sorted(path for path in references.iterdir() if path.is_dir()):
        readme = directory / "README.md"
        if not readme.is_file():
            errors.append(f"references/{directory.name}: missing README.md")
            continue
        if f"{directory.name}/README.md" not in routed:
            errors.append(f"SKILL.md: reference has no trigger: {directory.name}/README.md")
        index = readme.read_text()
        for path in sorted(directory.glob("*.md")):
            if path.name != "README.md" and not is_linked(path.name, index):
                errors.append(f"references/{directory.name}/README.md: unlinked reference {path.name}")
    return errors


def stack_profile_errors(references=REFERENCES):
    errors = []
    stacks = references / STACKS
    if not stacks.is_dir():
        return errors
    for path in sorted(stacks.glob("*.md")):
        text = path.read_text()
        label = f"references/{path.relative_to(references).as_posix()}"
        lines = len(text.splitlines())
        cap = STACK_README_LINE_CAP if path.name == "README.md" else STACK_LINE_CAP
        if lines > cap:
            errors.append(f"{label}: {lines} lines exceeds the {cap}-line cap")
        if path.name == "README.md":
            continue
        signals = re.search(r"^## Match signals[ \t]*$\n?(.*?)(?=^#{1,6} |\Z)", text, re.M | re.S)
        if signals is None:
            errors.append(f"{label}: missing ## Match signals section")
        elif not signals.group(1).strip():
            errors.append(f"{label}: empty ## Match signals section")
        if not re.search(r"^# \S", text, re.M):
            errors.append(f"{label}: missing # title")
    return errors


def validate():
    errors = []
    entry = (SKILL / "SKILL.md").read_text()
    errors.extend(frontmatter_errors(entry, SKILL.name))

    errors.extend(routing_errors(entry))
    errors.extend(stack_profile_errors())
    if len(entry.splitlines()) > 110:
        errors.append("SKILL.md: exceeds the repository's 110-line entrypoint budget")
    for name, cap in LINE_CAPS.items():
        lines = len((REFERENCES / name).read_text().splitlines())
        if lines > cap:
            errors.append(f"references/{name}: {lines} lines exceeds the {cap}-line cap")
    for name in RULE_ID_SOURCES:
        for rule_id in sorted(referenced_rule_ids(REFERENCES / name)):
            if not rule_is_defined(rule_id):
                errors.append(f"references/{name}: undefined rule ID {rule_id}")

    documents = [*ROOT.glob("*.md"), *ROOT.glob("packaging/*.md"), *SKILL.rglob("*.md"),
                 *ROOT.glob("docs/*.md"), *ROOT.glob("evals/**/*.md"), *CAREER_PLUGIN.rglob("*.md")]
    for path in documents:
        content = path.read_text()
        relative = path.relative_to(ROOT)
        fence = None
        for number, line in enumerate(content.splitlines(), 1):
            match = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
            if match:
                marker, suffix = match.groups()
                if fence is None:
                    fence = marker
                elif marker[0] == fence[0] and len(marker) >= len(fence) and not suffix.strip():
                    fence = None
            if fence is not None:
                continue
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", line):
                target = target.strip("<>").split("#", 1)[0]
                if not target or re.match(r"[a-z]+:", target) or "<" in target:
                    continue
                if not (path.parent / target).is_file():
                    errors.append(f"{relative}:{number}: broken link {target}")
        if fence is not None:
            errors.append(f"{relative}: unclosed fenced block")
        for block in re.findall(r"```json\s*\n(.*?)\n```", content, re.S):
            try:
                json.loads(block)
            except json.JSONDecodeError as error:
                errors.append(f"{relative}: invalid JSON example: {error}")
        if path.parent == REFERENCES or path.parent.parent == REFERENCES:
            for target in re.findall(r"`((?:\.\./)?[a-z][a-z-]+\.md)`", content):
                if not (path.parent / target).is_file():
                    errors.append(f"{relative}: missing sibling reference {target}")

    for path in [*ROOT.glob("scripts/*.py"), *SKILL.glob("scripts/*.py"),
                 *ROOT.glob("evals/**/*.py"), *ROOT.glob("tests/*.py")]:
        try:
            ast.parse(path.read_text(), filename=str(path))
        except SyntaxError as error:
            errors.append(str(error))
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    if plugin.get("name") != "craft" or marketplace["plugins"][0].get("name") != "craft":
        errors.append("Plugin and marketplace must name craft")
    if not re.fullmatch(r"\d+\.\d+\.\d+", plugin.get("version", "")):
        errors.append("Plugin version must be semantic major.minor.patch")
    errors.extend(career_errors())
    errors.extend(craft_career_id_errors())
    for directory in sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir()):
        if directory.name != "craft":
            errors.append(f"skills/{directory.name}: only craft belongs under the root skills/ folder; put other plugins under plugins/")
    reference_count = len(list(REFERENCES.rglob("*.md"))) + len(list((CAREER_SKILL / "references").rglob("*.md")))
    return errors, reference_count, len(documents)


if __name__ == "__main__":
    failures, references, documents = validate()
    for failure in failures:
        print(f"ERROR: {failure}", file=sys.stderr)
    if failures:
        sys.exit(1)
    print(f"PASS: {references} routed references, {documents} Markdown files, Python syntax, JSON examples and plugin manifests")
