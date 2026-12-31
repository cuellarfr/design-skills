#!/usr/bin/env python3
"""Build the copy of the plugin for Anthropic's plugin directory.

The directory only takes some file types, and up to 500 KiB of text. This
script copies the plugin without most of its examples, removes the mentions
of what it cuts, and checks the result. It stops with an error if something
doesn't fit, so fix main and run it again.

    python3 scripts/build-directory.py            # only check
    python3 scripts/build-directory.py some/dir   # also keep the copy there
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GITHUB = "https://github.com/cuellarfr/design-skills"

# Examples to keep, because the guides depend on them.
KEEP = (
    "design-systems/examples/tokens/",
    "design-systems/examples/design-md-example.md",
)
LIMIT = 500 * 1024
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
ACCEPTED = IMAGES | {".md", ".txt", ".json", ".yaml", ".yml"}
REFUSED_NAMES = {"CLAUDE.md", "CLAUDE.local.md", "AGENTS.md"}

README = f"""# Design Skills for AI Agents

Seven skills for the design work before and after the screen: deciding what to build, understanding the people it's for, and checking if it works.

{{skills}}

This is the copy for Anthropic's plugin directory. It leaves out most of the examples, to fit the directory's limits. The full version, with everything, is at [github.com/cuellarfr/design-skills]({GITHUB}).

Made by [Carlos Cuellar](https://cuellar.fr/about), a lead product designer. See them at [skills.cuellar.fr](https://skills.cuellar.fr).
"""

MENTION = re.compile(r"`((?:references|templates|examples)/[^`\s]*)`")


def remove_mentions(text, cut, where, errors):
    """Remove list items and sentences that mention a file that was cut."""
    lines = []
    for line in text.split("\n"):
        if not any(cut(m) for m in MENTION.findall(line)):
            lines.append(line)
        elif line.startswith("- `examples/"):
            continue
        elif line.startswith(("|", "- ", "#")) or re.match(r"\d+\. ", line):
            errors.append(f"{where}: can't remove this mention by itself: {line}")
        else:
            sentences = re.split(r"(?<=[.!?:]) (?=[A-Z`*])", line)
            rest = " ".join(s for s in sentences if not any(cut(m) for m in MENTION.findall(s)))
            if rest:
                lines.append(rest)
            elif lines and lines[-1] == "":
                lines.pop()
    return "\n".join(lines)


def build(out):
    errors = []
    ignore = shutil.ignore_patterns(".DS_Store")
    shutil.copytree(ROOT / "skills", out / "skills", ignore=ignore)
    (out / ".claude-plugin").mkdir()
    shutil.copy(ROOT / ".claude-plugin/plugin.json", out / ".claude-plugin")
    shutil.copy(ROOT / "CHANGELOG.md", out)
    shutil.copy(ROOT / "LICENSE", out / "LICENSE.md")

    skills = sorted(p for p in (out / "skills").iterdir() if p.is_dir())
    (out / "README.md").write_text(README.format(skills=", ".join(f"`{s.name}`" for s in skills)))

    for skill in skills:
        removed = set()
        for file in sorted((skill / "examples").rglob("*")):
            if file.is_file() and not str(file.relative_to(out / "skills")).startswith(KEEP):
                removed.add(str(file.relative_to(skill)))
                file.unlink()
        if (skill / "examples").exists() and not any((skill / "examples").iterdir()):
            (skill / "examples").rmdir()

        # An HTML template becomes a Markdown file with the same code inside.
        pages = {}
        for file in sorted((skill / "templates").glob("*.html")):
            code = file.read_text().rstrip()
            if "```" in code:
                errors.append(f"{skill.name}: {file.name} has ``` in it")
            title = file.stem.replace("-", " ").title()
            file.with_suffix(".md").write_text(
                f"# {title}\n\nThe code of a page. Copy it into a new `.html` file, and follow the comment inside it.\n\n```html\n{code}\n```\n"
            )
            file.unlink()
            pages[f"templates/{file.name}"] = f"templates/{file.stem}.md"

        for file in sorted(skill.rglob("*.md")):
            where = str(file.relative_to(out))
            old = file.read_text()
            text = remove_mentions(old, removed.__contains__, where, errors)
            for before, after in pages.items():
                text = text.replace(f"`{before}`", f"`{after}`")
            if file == skill / "SKILL.md" and removed:
                link = f"- [Complete examples on GitHub]({GITHUB}/tree/main/skills/{skill.name}/examples)\n"
                text, found = re.subn(r"^(\*\*Examples.*\n|## Examples\n\n)", lambda m: m[0] + link, text, flags=re.M)
                if found != 1:
                    errors.append(f"{where}: needs one Examples list, and has {found}")
            if text != old:
                file.write_text(text)
    return errors


def check(out):
    errors = []
    size = 0
    for file in sorted(p for p in out.rglob("*") if p.is_file()):
        name = str(file.relative_to(out))
        if file.suffix.lower() not in ACCEPTED or file.name in REFUSED_NAMES:
            errors.append(f"{name}: the directory doesn't accept this file")
        if file.suffix.lower() not in IMAGES:
            size += file.stat().st_size
    if size > LIMIT:
        errors.append(f"{size / 1024:.0f} KiB is over the limit of {LIMIT // 1024}")

    for skill in sorted(p for p in (out / "skills").iterdir() if p.is_dir()):
        for file in sorted(skill.rglob("*.md")):
            where = str(file.relative_to(out))
            text = file.read_text()
            for mention in MENTION.findall(text):
                if not (skill / mention).exists():
                    errors.append(f"{where}: mentions {mention}, which isn't there")
            for link in re.findall(r"\]\((?!https?:|mailto:|#)([^)\s]+)\)", text):
                if not (file.parent / link.split("#")[0]).exists():
                    errors.append(f"{where}: links to {link}, which isn't there")
    return errors, size


def main():
    if len(sys.argv) > 2:
        sys.exit(__doc__)
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp) / "plugin"
        out.mkdir()
        errors = build(out)
        more, size = check(out)
        errors += more
        if errors:
            sys.exit("\n".join(["The directory's copy has problems:"] + [f"- {e}" for e in errors]))
        if len(sys.argv) == 2:
            target = Path(sys.argv[1])
            if target.exists():
                sys.exit(f"{target} already exists. Choose a new folder.")
            shutil.copytree(out, target)
        count = sum(p.is_file() for p in out.rglob("*"))
        print(f"OK: {count} files, {size / 1024:.0f} of {LIMIT // 1024} KiB")


if __name__ == "__main__":
    main()
