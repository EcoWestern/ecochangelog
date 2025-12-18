from __future__ import annotations
import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

TYPE_MAP = {
    "feat": "Features",
    "fix": "Fixes",
    "perf": "Performance",
    "docs": "Documentation",
    "refactor": "Refactors",
    "test": "Tests",
    "chore": "Chores",
    "build": "Build",
    "ci": "CI",
}

CC_RE = re.compile(r"^(?P<type>[a-zA-Z]+)(\([^)]+\))?(!)?:\s+(?P<msg>.+)$")

def git_log(max_commits: int) -> list[str]:
    cmd = ["git", "log", f"--max-count={max_commits}", "--pretty=%s"]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode("utf-8", errors="replace").strip() or "git log failed")
    lines = p.stdout.decode("utf-8", errors="replace").splitlines()
    return [l.strip() for l in lines if l.strip()]

def group(commits: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for subject in commits:
        m = CC_RE.match(subject)
        if m:
            t = m.group("type").lower()
            msg = m.group("msg").strip()
            section = TYPE_MAP.get(t, t.upper())
        else:
            section = "Other"
            msg = subject.strip()
        out.setdefault(section, []).append(msg)
    return out

def render(groups: dict[str, list[str]]) -> str:
    today = date.today().isoformat()
    order = list(TYPE_MAP.values()) + ["Other"]
    lines = [f"# Changelog", "", f"## Unreleased ({today})", ""]
    for sec in order:
        items = groups.get(sec)
        if not items:
            continue
        lines.append(f"### {sec}")
        for it in items:
            lines.append(f"- {it}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ecochangelog", description="Generate a Markdown changelog from git log.")
    p.add_argument("--max", type=int, default=300, help="Max commits to read from git log.")
    p.add_argument("--out", help="Write to a file instead of stdout.")
    return p

def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        commits = git_log(args.max)
        groups = group(commits)
        md = render(groups)
        if args.out:
            Path(args.out).write_text(md, encoding="utf-8")
        else:
            sys.stdout.write(md)
        return 0
    except Exception as e:
        print(f"ecochangelog: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
