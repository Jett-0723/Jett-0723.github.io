#!/usr/bin/env python3
"""Create an unpublished Markdown project from the starter template."""
import argparse
from pathlib import Path
import re
import json

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description="Create a draft portfolio project.")
parser.add_argument("slug", help="Lowercase letters, digits and hyphens, e.g. my-network-lab")
parser.add_argument("title", help="Project title")
args = parser.parse_args()
if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
    parser.error("slug must use lowercase English letters, digits and hyphens")
if not args.title.strip():
    parser.error("title cannot be empty")
dest = ROOT / "content" / "projects" / args.slug
if dest.exists():
    parser.error(f"Already exists: {dest.relative_to(ROOT)}")
template = (ROOT / "templates" / "project.md").read_text(encoding="utf-8")
template = template.replace('title: "在此填寫專案名稱"', "title: " + json.dumps(args.title.strip(), ensure_ascii=False), 1)
dest.mkdir(parents=True)
(dest / "index.md").write_text(template, encoding="utf-8")
print(f"Created draft: {dest.relative_to(ROOT)}/index.md")
print("Fill in the details, add an optional feature.webp / feature.jpg, then change draft: true to draft: false.")
