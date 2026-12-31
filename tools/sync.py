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
import datetime
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit

GITHUB = re.compile(r"(?:https://github\.com/|git@github\.com:)([\w.-]+/[\w.-]+?)(?:\.git)?/?$")
# Match simple inline links and an image used as the entire link label.
LABEL = r'[^\[\]\n]*'
DESTINATION = r'(?:<[^<>\n]*>|[^<>\s()]+)'
TITLE = r"\s+(?:\"[^\"\n]*\"|'[^'\n]*')"
QUOTE_MARK = r' {0,3}>[ \t]?'
INDENT_MARK = r'(?: {4}| {0,3}\t)'
# Tokenize indentation separately so deep quote prefixes never backtrack into spaces.
MARKDOWN = re.compile(
    rf"(?P<literal><!--.*?-->)|(?P<line_prefix>^(?=[> \t])(?:{QUOTE_MARK})*(?P<indent>[ \t]*))"
    r"|(?P<ticks>`+)"
    rf"|(?P<image>!)?\[(?P<label>(?P<preview>!\[{LABEL}\]\({DESTINATION}(?:{TITLE})?\))|{LABEL})\]"
    rf"(?P<target>\((?P<url>{DESTINATION})(?P<title>{TITLE})?\))",
    re.M | re.S,
)
TICK_RUNS = re.compile(r'`+|\n[ \t\r]*\n')
QUOTE_PREFIX = re.compile(QUOTE_MARK)
FENCE = re.compile(r' {0,3}(`{3,}|~{3,})([^\n]*)')
INDENT = re.compile(INDENT_MARK)
LIST_MARK = re.compile(r'(?:[-+*]|[0-9]{1,9}[.)])(?:[ \t]+|(?=[\r\n]|$))')
THEMATIC_BREAK = re.compile(r'(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,})[\r\n]*$')


def markdown_blocks(text):
    """Yield (literal, text, list prose offsets) chunks."""
    fence = ''
    depth = fence_indent = 0
    comment = False
    list_level = 0
    list_indents = []
    prose = []
    list_prose = set()
    prose_size = 0
    for line in text.splitlines(keepends=True):
        level = 0
        body = line
        # Once inside a fence, '> ' in the code is not an extra quote container.
        while not fence or level < depth:
            prefix = QUOTE_PREFIX.match(body)
            if not prefix:
                break
            level += 1
            body = body[prefix.end():]
        blank = not body.strip()
        content = body.lstrip(' \t')
        indent = len(body[:len(body) - len(content)].expandtabs(4))
        # A fence cannot outlive its containing quote or list item.
        if fence and (level < depth or (not blank and indent < fence_indent)):
            fence = ''
        if level != list_level:
            list_indents.clear()
            list_level = level
        if not blank:
            while list_indents and indent < list_indents[-1]:
                list_indents.pop()
        # Indented code is four columns beyond the current item's content column.
        list_indent = list_indents[-1] if list_indents else 0
        relative = ' ' * (indent - list_indent) + content if list_indent else body
        if fence:
            closing = relative.strip(' \t\r\n')
            if (level == depth and not INDENT.match(relative)
                    and len(closing) >= len(fence) and not closing.strip(fence[0])):
                fence = ''
        elif comment or relative.lstrip(' ').startswith('<!--'):
            comment = '-->' not in relative
        else:
            continued = list_indent and indent - list_indent < 4
            item_code = False
            if not INDENT.match(relative) and not THEMATIC_BREAK.fullmatch(content):
                marker = LIST_MARK.match(content)
                if marker:
                    marker_end = len(marker[0].rstrip(' \t'))
                    padding = len((' ' * indent + marker[0]).expandtabs(4)) - indent - marker_end
                    list_indent = indent + marker_end + (padding if 1 <= padding <= 4 else 1)
                    list_indents.append(list_indent)
                    item_code = padding > 4
                    relative = content[marker.end():]
            if not item_code:
                opener = FENCE.match(relative)
                if opener and (opener[1][0] == '~' or '`' not in opener[2]):
                    fence, depth, fence_indent = opener[1], level, list_indent
                else:
                    if continued:
                        list_prose.add(prose_size)
                    prose.append(line)
                    prose_size += len(line)
                    continue
        if prose:
            yield False, ''.join(prose), list_prose
            prose.clear()
            list_prose = set()
            prose_size = 0
        yield True, line, ()
    if prose:
        yield False, ''.join(prose), list_prose


def rewrite_inline(text, replace, list_prose):
    # Index equal-length runs once; repeated forward searches can go quadratic.
    closing = {}
    previous = {}
    for token in TICK_RUNS.finditer(text):
        if token[0].startswith('`'):
            start = previous.get(len(token[0]))
            if start is not None:
                closing[start] = token.end()
            previous[len(token[0])] = token.start()
        else:
            previous.clear()

    parts = []
    pos = 0
    while match := MARKDOWN.search(text, pos):
        parts.append(text[pos:match.start()])
        pos = match.end()
        if match['line_prefix']:
            if match.start() not in list_prose and INDENT.match(match['indent']):
                end = text.find('\n', pos)
                pos = len(text) if end == -1 else end
            parts.append(text[match.start():pos])
        elif match['ticks']:
            pos = closing.get(match.start(), pos)
            parts.append(text[match.start():pos])
        elif match['literal']:
            parts.append(match[0])
        else:
            parts.append(replace(match))
    parts.append(text[pos:])
    return ''.join(parts)


def rewrite_links(text, source, destination, mirrored, held, upstream, ref, published):
    """Keep archive links local; link intentionally omitted public files upstream."""
    def replace(match):
        original_label = match['label']
        image = match['image'] or ''
        preview = match['preview']
        fallback = None
        if preview:
            embedded = replace(MARKDOWN.fullmatch(preview))
            if embedded.startswith('!['):
                label = embedded
            else:
                # Prefer the enclosing link's target; if it is omitted, use the image's fallback.
                label = preview[2:preview.index(']')] or 'Image'
                fallback = embedded
        else:
            label = original_label

        url_text = match['url']
        angle = url_text.startswith('<')

        def original_link():
            if label == original_label:
                return match[0]
            return f'{image}[{label}]{match["target"]}'

        def link(label, target, image=''):
            if angle:
                target = f'<{target}>'
            return f'{image}[{label}]({target}{match["title"] or ""})'

        try:
            url = urlsplit(url_text[1:-1] if angle else url_text)
        except ValueError:
            return original_link()
        if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
            return original_link()
        relative = unquote(url.path)
        path = posixpath.normpath(posixpath.join(posixpath.dirname(source), relative))
        label = label or posixpath.basename(path)
        if path in held:
            return fallback if fallback is not None else label
        if path in mirrored:
            directory = posixpath.dirname(destination)
            target = mirrored[path]
            if posixpath.normpath(posixpath.join(directory, relative)) == target:
                return original_link()
            rebased = quote(posixpath.relpath(target, directory or '.'))
            if relative.endswith('/'):
                rebased += '/'
            url_text = urlunsplit(('', '', rebased, url.query, url.fragment))
            return link(label, url_text, image)
        if not upstream or path not in published:
            return fallback if fallback is not None else label
        kind = 'tree' if any(p.startswith(path + '/') for p in published) else 'blob'
        target = urlunsplit(('https', 'github.com',
                             f'/{upstream}/{kind}/{quote(ref, safe="")}/{quote(path)}',
                             url.query, url.fragment))
        return link(label, target)

    return ''.join(chunk if literal else rewrite_inline(chunk, replace, list_prose)
                   for literal, chunk, list_prose in markdown_blocks(text))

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
        public = is_public(remote)
        tracked = set(git(repo, "ls-files").splitlines()) if public else set()
        remote_name = GITHUB.fullmatch(remote) if public else None
        origin = 'refs/remotes/origin/'
        default = git(repo, 'symbolic-ref', '-q', origin + 'HEAD') if remote_name else ''
        candidates = ([default] if default.startswith(origin) else []) + [origin + name for name in ('main', 'master')]
        remote_ref = next((name for name in dict.fromkeys(candidates)
                           if git(repo, 'show-ref', '--verify', name)), '') if remote_name else ''
        ref = remote_ref.removeprefix(origin)
        published = set(git(repo, 'ls-tree', '-r', '-t', '--name-only', remote_ref).splitlines()) if remote_ref else set()
        files = [repo / "README.md"]
        for sub, pat in (("notes", "**/*"), ("private", "*.md"), ("docs", "**/*.md")):
            if (repo / sub).is_dir():
                files += sorted((repo / sub).glob(pat))
        for pat in EXTRA:
            files += sorted(repo.glob(pat))
        got = {ROOT: 0, PRIV: 0}
        pending = []
        for f in files:
            if not f.is_file() or f.suffix not in TEXT:
                continue
            rel = f.relative_to(repo)
            raw = f.read_text()
            hit = None if str(rel) in tracked else next((rx.pattern for rx in withhold if rx.search(raw)), None)
            if f"projects/{repo.name}/" in hold:
                hit = "hold.txt"
            base = PRIV if hit else ROOT
            original = rel.as_posix()
            if hit:
                kept.append(f"{repo.name}/{rel} (/{hit}/)")
            elif rel.parts[0] == "private":
                rel = Path("research", *rel.parts[1:])
            pending.append((base, rel, f, original, raw))
        mirrored = {}
        for base, rel, _, original, _ in pending:
            if base == ROOT:
                # Source and archive paths have the same depth, including relocated private/ pages.
                source = Path(original)
                mirrored.update((src.as_posix(), dest.as_posix())
                                for src, dest in zip((source, *source.parents), (rel, *rel.parents)))
        held = {original for base, _, _, original, _ in pending if base == PRIV}
        for base, rel, f, original, raw in pending:
            if f.suffix == '.md' and base == ROOT:
                raw = rewrite_links(raw, original, rel.as_posix(), mirrored, held,
                                    remote_name[1] if remote_name else '', ref, published)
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
