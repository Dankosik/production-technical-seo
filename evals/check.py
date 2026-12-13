"""Check this distribution offline. External URLs are checked for syntax only."""
from pathlib import Path
import re
from urllib.parse import urlsplit
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EVALS = ROOT / "evals"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def check():
    entries = sorted(SKILLS.glob("*/SKILL.md"))
    require(entries and (ROOT / ".agents/skills").resolve() == SKILLS, "discovery path")
    docs = [ROOT / "README.md"]
    for folder in (SKILLS, EVALS, ROOT / "lab"):
        docs.extend(folder.rglob("*.md"))
    reachable = set()
    links = {}
    external = set()
    for path in docs:
        source = path.read_text(encoding="utf-8")
        require(source.strip(), f"empty file {path}")
        links[path] = set()
        for target in re.findall(r"\[[^\]\n]+\]\(([^)\n]*)\)", source):
            parsed = urlsplit(target)
            if parsed.scheme:
                require(parsed.scheme == "https" and parsed.hostname and not re.search(r"\s", target),
                        f"bad URL {target} in {path}")
                external.add(target)
                continue
            resolved = (path.parent / parsed.path).resolve()
            require(target and not parsed.netloc and not parsed.fragment and resolved.exists()
                    and resolved.is_relative_to(ROOT), f"bad local link {target} in {path}")
            if path.is_relative_to(SKILLS):
                require(resolved.is_relative_to(SKILLS), f"external skill dependency {target}")
            links[path].add(resolved)
    names = set()
    for entry in entries:
        source = entry.read_text(encoding="utf-8")
        match = re.fullmatch(r"---\n(.+?)\n---\n(.+)", source, re.S)
        require(match and match[2].strip(), f"bad skill {entry}")
        meta = yaml.safe_load(match[1])
        name, desc = meta["name"], meta["description"]
        require(name == entry.parent.name and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)
                and len(name) <= 64 and name not in names, entry)
        require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024, entry)
        require(entry in links[ROOT / "README.md"], f"undocumented {entry}")
        names.add(name)
    pending = list(entries)
    while pending:
        path = pending.pop()
        if path not in reachable:
            reachable.add(path)
            pending.extend(links.get(path, set()))
    missing = set(SKILLS.rglob("*.md")) - reachable
    require(not missing, f"unreachable files {missing}")
    tasks, criteria = [{x.stem: x for x in (EVALS / group).glob("*.md")}
                       for group in ("tasks", "criteria")]
    expected = {f"{i:02}" for i in range(1, 41)}
    for label, files in [("tasks", tasks), ("criteria", criteria)]:
        require(files.keys() == expected, f"unexpected or missing {label}: {files.keys() ^ expected}")
    for left in (1, 5, 9, 13, 17, 21, 25, 29, 33, 35):
        pair = [tasks[f"{i:02}"] for i in (left, left + 1)]
        first, second = [p.read_text(encoding="utf-8").splitlines() for p in pair]
        require(len(first) == len(second) and sum(a != b for a, b in zip(first, second)) == 1,
                f"expected one changed premise between {pair[0].name} and {pair[1].name}")
    print(f"{len(entries)} skills, {len(reachable)-len(entries)} references, "
          f"{len(tasks)} tasks, {sum(map(len, links.values()))} local links, "
          f"{len(external)} HTTPS targets (syntax only)")


if __name__ == "__main__":
    check()
