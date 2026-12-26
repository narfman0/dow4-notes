#!/usr/bin/env python3
"""Collect every written DoW4 note on this machine into this repo (public) and its private twin.

Sources (read only, never changed):
  - the agent's working notes: ~/.hermes/skills/software-development/dow4-modding (SKILL.md split
    by section into guide/, references/ copied beside them)
  - every ~/workspace/dow4-*/ project: README.md, notes/, private/*.md, docs/*.md and the EXTRA
    patterns -> projects/<name>/

What goes where:
  - public (this repo): everything written, also about unreleased projects and other games. Only
    notes: never a game's own files, models, textures or sounds. A project's private/ folder is
    published here as research/
  - private (../dow4-notes-private): guide sections whose title ends in "(private)", guide files
    listed in the private repo's hold.txt (a line projects/<name>/ there holds a whole project), and
    project files that contain a word from withhold.txt
    and are not already published in a repo that is PUBLIC on GitHub (asked through gh)
The private repo's withhold.txt lists words that must not be published from here (home network,
a project that asks not to be linked). In the guide a match stops the run before anything is
committed; a project file with a match goes to the private repo and is named in the output.

Everything under guide/ and projects/ (both repos) is rewritten on each run; edit the source, then
rerun.  Usage: tools/sync.py   (then commit and push both repos)
"""
import re, shutil, subprocess, sys, datetime
from pathlib import Path

HOME = Path.home()
ROOT = Path(__file__).resolve().parent.parent
PRIV = ROOT.parent / "dow4-notes-private"
SKILL = HOME / ".hermes/skills/software-development/dow4-modding"
WORK = HOME / "workspace"
TEXT = {".md", ".tsv", ".txt", ".json"}
# written notes that sit in git-ignored output folders
EXTRA = ("out/*/README.md", "out/*/report.md", "dumps/*/NOTE.txt")

def tilde(p): return "~/" + str(Path(p).relative_to(HOME))

def slug(title):
    s = re.sub(r"\(.*?\)", "", title.lower())
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def header(src):
    return f"<!-- Copy of {tilde(src)}. Edit the source, then run tools/sync.py. -->\n\n"

def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""

def is_public(remote):
    m = re.search(r"github\.com[:/](.+?)(?:\.git)?$", remote)
    if not m:
        return False
    r = subprocess.run(["gh", "repo", "view", m.group(1), "--json", "visibility", "-q", ".visibility"],
                       capture_output=True, text=True)
    return r.returncode == 0 and r.stdout.strip() == "PUBLIC"

def lines(path):
    return [l.strip() for l in path.read_text().splitlines() if l.strip() and not l.startswith("#")] if path.is_file() else []

def main():
    if not (PRIV / "withhold.txt").is_file():
        sys.exit(f"{PRIV}/withhold.txt is missing: clone the private repo beside this one first")
    withhold = [re.compile(l, re.I) for l in lines(PRIV / "withhold.txt")]
    hold = set(lines(PRIV / "hold.txt"))
    rows = {ROOT: [], PRIV: []}
    checked, repos, kept = [], [], []
    for base in (ROOT, PRIV):
        for d in ("guide", "projects"):
            shutil.rmtree(base / d, ignore_errors=True)

    def write(base, rel, text, src, note="", check=False):
        dest = base / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
        rows[base].append((str(rel), tilde(src) + note, len(text.encode())))
        if check and base is ROOT:
            checked.append(dest)

    # 1. the skill, one file per "## " section
    body = re.sub(r"\A---\n.*?\n---\n", "", (SKILL / "SKILL.md").read_text(), flags=re.S)
    parts = re.split(r"(?m)^(?=## )", body)
    total = len(parts[0])  # the "# title" line before the first section
    nsec = {ROOT: 0, PRIV: 0}
    for part in parts[1:]:
        title = re.match(r"## (.+)\n", part).group(1).strip()
        rel = Path("guide") / f"{slug(title)}.md"
        base = PRIV if title.lower().endswith("(private)") or str(rel) in hold else ROOT
        text = header(SKILL / "SKILL.md") + "#" + part.lstrip("#").rstrip() + "\n"
        write(base, rel, text, SKILL / "SKILL.md", f' section "{title}"', check=True)
        nsec[base] += 1
        total += len(part)
    if total != len(body):
        sys.exit(f"skill split lost {len(body) - total} characters")
    if (SKILL / "references").is_dir():
        for ref in sorted((SKILL / "references").glob("*")):
            if ref.suffix in TEXT:
                rel = Path("guide/references") / ref.name
                write(PRIV if str(rel) in hold else ROOT, rel, header(ref) + ref.read_text(), ref, check=True)

    # 2. project repos
    for repo in sorted(WORK.glob("dow4-*")):
        if not repo.is_dir() or repo.resolve() in (ROOT, PRIV.resolve()):
            continue
        if (repo / ".git").is_file():      # a git worktree of another checkout: the same files twice
            continue
        remote = git(repo, "remote", "get-url", "origin")
        tracked = set(git(repo, "ls-files").splitlines()) if is_public(remote) else set()
        files = [repo / "README.md"]
        for sub, pat in (("notes", "**/*"), ("private", "*.md"), ("docs", "**/*.md")):
            if (repo / sub).is_dir():
                files += sorted((repo / sub).glob(pat))
        for pat in EXTRA:
            files += sorted(repo.glob(pat))
        got = {ROOT: 0, PRIV: 0}
        for f in files:
            if not f.is_file() or f.suffix not in TEXT:
                continue
            rel = f.relative_to(repo)
            raw = f.read_text()
            hit = None if str(rel) in tracked else next((rx.pattern for rx in withhold if rx.search(raw)), None)
            if f"projects/{repo.name}/" in hold:
                hit = "hold.txt"
            base = PRIV if hit else ROOT
            if hit:
                kept.append(f"{repo.name}/{rel} (/{hit}/)")
            elif rel.parts[0] == "private":
                rel = Path("research", *rel.parts[1:])
            write(base, Path("projects") / repo.name / rel, (header(f) + raw) if f.suffix == ".md" else raw, f)
            got[base] += 1
        head = git(repo, "log", "-1", "--format=%h %s")
        repos.append((repo.name, remote or "no remote", head[:70] or "no commits", got[ROOT], got[PRIV]))

    # 3. nothing withheld may be in what was just written for publishing
    bad = [(p.relative_to(ROOT), rx.pattern, n) for p in checked for n, line in enumerate(p.read_text().splitlines(), 1)
           for rx in withhold if rx.search(line)]
    if bad:
        for p, pat, n in bad:
            print(f"WITHHELD WORD /{pat}/ in {p}:{n}", file=sys.stderr)
        for d in ("guide", "projects"):
            shutil.rmtree(ROOT / d, ignore_errors=True)
        sys.exit("public copy removed; move those passages to the (private) section of the source and rerun")

    # 4. manifests
    for base in (ROOT, PRIV):
        r = rows[base]
        out = [f"# Sources\n\nWritten by `tools/sync.py` on {datetime.date.today()}. {len(r)} files, "
               f"{sum(x[2] for x in r):,} bytes.\n\n"]
        if base is ROOT:
            out.append("## Project repos at sync time\n\n| Repo | Remote | Last commit | Files copied |\n|---|---|---|---|\n")
            out += [f"| `{a}` | {b} | {c.replace('|', '/')} | {d} |\n" for a, b, c, d, e in repos if d]
            out.append("\n")
        out.append("## Files\n\n| File here | Source | Bytes |\n|---|---|---|\n")
        out += [f"| `{a}` | `{b}` | {c:,} |\n" for a, b, c in r]
        (base / "SOURCES.md").write_text("".join(out))
    for base, name in ((ROOT, "public"), (PRIV, "private")):
        print(f"{name}: {len(rows[base])} files, {sum(x[2] for x in rows[base]):,} bytes, {nsec[base]} guide sections")
    for k in kept:
        print("kept private:", k)

if __name__ == "__main__":
    main()
