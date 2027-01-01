#!/usr/bin/env python3
"""
Validate an Agent Skill package before shipping or uploading.

Checks the rules that actually reject uploads and that ECC's own validators
enforce:

  1. SKILL.md exists at the package root.
  2. YAML frontmatter present, delimited by --- on line 1.
  3. name: present, <= 64 chars, lowercase/digits/hyphens only,
     no leading/trailing/double hyphens, equals the package directory name,
     and does not contain the reserved words "anthropic" or "claude".
  4. description: present, non-empty, <= 1024 chars, inline or folded scalar
     (never a literal block scalar |, |-, |+), no XML tags.
  5. Body under `max_body_lines` (default 500; spec hard ceiling 800).
  6. Package total uncompressed size under `max_size_mb` (default 30 MB).
  7. No obvious secrets in any text file.
  8. Every relative file reference in SKILL.md resolves.

Usage:
    python3 validate_skill.py <path-to-skill-dir>
    python3 validate_skill.py <path-to-skill-dir> --strict
Exit code 0 = pass, 1 = fail.
"""

import argparse
import os
import re
import sys

RESERVED = ("anthropic", "claude")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
XML_RE = re.compile(r"</?[A-Za-z][^>]*>")
SECRET_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9]{20,}"), "possible OpenAI-style API key"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "possible GitHub token"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "possible AWS access key id"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
    (re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"),
     "hardcoded credential"),
]


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []
        self.notes = []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def note(self, msg):
        self.notes.append(msg)


def extract_frontmatter(text):
    """Return (frontmatter_dict_raw_lines, error)."""
    if not text.startswith("---"):
        return None, "SKILL.md does not start with '---' on line 1"
    m = re.match(r"^---\r?\n(.*?)\r?\n---\s*(\r?\n|$)", text, re.S)
    if not m:
        return None, "frontmatter is not closed with a '---' line"
    return m.group(1).splitlines(), None


def get_scalar(lines, key):
    """Return (value, is_block_scalar). Supports inline and folded/block."""
    for i, line in enumerate(lines):
        m = re.match(r"^%s:\s*(.*)$" % re.escape(key), line)
        if not m:
            continue
        raw = m.group(1).strip()
        if raw in ("|", "|-", "|+", ">", ">-", ">+"):
            buf = []
            for nxt in lines[i + 1:]:
                if re.match(r"^[A-Za-z0-9_.-]+:\s", nxt):
                    break
                if nxt.strip() == "" and buf:
                    break
                buf.append(nxt.strip())
            return " ".join(x for x in buf if x), True
        if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "'\"":
            raw = raw[1:-1]
        return raw, False
    return None, False


def resolve_refs(body, root, report):
    """Check that relative file references in the body exist."""
    for ref in sorted(set(re.findall(r"`((?:references|scripts|assets|templates)/[^`\s]+)`", body))):
        if any(ch in ref for ch in "*?<>"):
            continue
        target = os.path.join(root, ref)
        if not os.path.exists(target):
            report.err("SKILL.md references missing file: %s" % ref)
        else:
            report.note("reference ok: %s" % ref)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill_dir")
    ap.add_argument("--max-body-lines", type=int, default=500)
    ap.add_argument("--max-size-mb", type=float, default=30.0)
    ap.add_argument("--strict", action="store_true",
                    help="treat warnings as errors")
    args = ap.parse_args()

    root = os.path.abspath(args.skill_dir)
    r = Report()

    if not os.path.isdir(root):
        print("FAIL: not a directory: %s" % root)
        return 1

    skill_path = os.path.join(root, "SKILL.md")
    if not os.path.isfile(skill_path):
        print("FAIL: SKILL.md not found at package root (%s)" % root)
        return 1

    text = open(skill_path, encoding="utf-8", errors="replace").read()
    fm_lines, fm_err = extract_frontmatter(text)
    if fm_err:
        r.err(fm_err)
        fm_lines = []

    body = text
    if fm_lines:
        body = re.sub(r"^---\r?\n.*?\r?\n---\s*", "", text, count=1, flags=re.S)

    # --- name ---------------------------------------------------------
    name, _ = get_scalar(fm_lines, "name")
    dir_name = os.path.basename(root.rstrip(os.sep))
    if not name:
        r.err("frontmatter missing required field: name")
    else:
        if len(name) > 64:
            r.err("name is %d chars (max 64)" % len(name))
        if not NAME_RE.match(name):
            r.err("name '%s' must be lowercase letters, digits and single hyphens" % name)
        for word in RESERVED:
            if word in name.lower():
                r.err("name contains reserved word '%s'" % word)
        if name != dir_name:
            r.err("name '%s' does not match directory name '%s'" % (name, dir_name))
        if XML_RE.search(name):
            r.err("name contains XML tags")

    # --- description ---------------------------------------------------
    desc, is_block = get_scalar(fm_lines, "description")
    if not desc:
        r.err("frontmatter missing required field: description")
    else:
        if len(desc) > 1024:
            r.err("description is %d chars (max 1024)" % len(desc))
        elif len(desc) > 200:
            r.note("description is %d chars — valid for API/Claude Code, but the "
                   "Claude.ai upload form has been reported to cap at 200" % len(desc))
        if is_block:
            raw_indicator = [l for l in fm_lines if re.match(r"^description:\s*[|>]", l)]
            if any(re.search(r"[|]\s*$|[|][-+]?\s*$", l) for l in raw_indicator):
                r.err("description uses a literal block scalar (|) — use inline or folded (>)")
        if XML_RE.search(desc):
            r.err("description contains XML tags")
        for word in RESERVED:
            if word in desc.lower():
                # The Agent Skills spec forbids reserved words in `name` only.
                # Keep this as a note so the word can still aid discovery.
                r.note("description mentions '%s' (allowed: reserved-word rule applies to name)" % word)
        low = desc.lower()
        if "use when" not in low and "use for" not in low:
            r.warn("description has no 'Use when' / 'Use for' trigger clause — discovery will suffer")

    # --- size / lines ---------------------------------------------------
    body_lines = len(body.splitlines())
    if body_lines > 800:
        r.err("body is %d lines — spec hard ceiling is 800" % body_lines)
    elif body_lines > args.max_body_lines:
        r.warn("body is %d lines (soft cap %d) — split into references/"
               % (body_lines, args.max_body_lines))

    total = 0
    files = 0
    for dirpath, _dirnames, filenames in os.walk(root):
        for f in filenames:
            p = os.path.join(dirpath, f)
            if os.path.isfile(p):
                total += os.path.getsize(p)
                files += 1
    mb = total / (1024.0 * 1024.0)
    if mb > args.max_size_mb:
        r.err("package is %.1f MB uncompressed (max %.0f MB)" % (mb, args.max_size_mb))
    r.note("package: %d files, %.2f MB uncompressed" % (files, mb))

    # --- secrets --------------------------------------------------------
    for dirpath, _dirnames, filenames in os.walk(root):
        for f in filenames:
            if not f.lower().endswith((".md", ".py", ".js", ".ts", ".json", ".sh", ".txt", ".yaml", ".yml")):
                continue
            p = os.path.join(dirpath, f)
            try:
                content = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            for rx, label in SECRET_PATTERNS:
                if rx.search(content):
                    r.err("%s: %s in %s" % (label, label, os.path.relpath(p, root)))

    # --- references ------------------------------------------------------
    resolve_refs(body, root, r)

    # --- report ----------------------------------------------------------
    print("=" * 68)
    print("SKILL VALIDATION: %s" % dir_name)
    print("=" * 68)
    print("  name        : %s" % (name or "<missing>"))
    print("  description : %d chars" % (len(desc or "")))
    print("  body lines  : %d" % body_lines)
    print()
    for n in r.notes:
        print("  · %s" % n)
    for w in r.warnings:
        print("  WARN  %s" % w)
    for e in r.errors:
        print("  ERROR %s" % e)

    fail = bool(r.errors) or (args.strict and bool(r.warnings))
    print()
    print("RESULT: %s (%d errors, %d warnings)"
          % ("FAIL" if fail else "PASS", len(r.errors), len(r.warnings)))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
