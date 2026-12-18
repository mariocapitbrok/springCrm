#!/usr/bin/env python3
"""Documentation checks for docs/ and ai/.

Usage: check_docs.py [--root PATH] [--strict]

Python 3.8+, standard library only. PyYAML is optional: without it the OpenAPI
checks are skipped with a warning. Exit code is 1 when any ERROR is found (or
any WARN with --strict), otherwise 0.

ERROR  broken relative link, doc not reachable from docs/index.md, ai/ file
       not registered in ai/README.md, bad file name (journal logs and prompts
       must be YYYY-MM-DD_slug.md, everything else snake_case), invalid OpenAPI,
       agent without a known capability profile
WARN   missing Status/Visibility header, mixed Java versions, unversioned
       /api/ path, model name outside ai/models.md, OpenAPI check skipped
"""
import argparse
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

DOC_DIRS = ("docs", "ai")
PRIVATE = "docs/private"
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SCHEME_RE = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)
SNAKE_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*\.[a-z0-9]+$")
DATED_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_[a-z0-9]+(_[a-z0-9]+)*\.md$")
JOURNAL_DIRS = ("docs/journal/logs/", "docs/journal/prompts/")
TIMESTAMP_RE = re.compile(r"^\d{8,}")
MODEL_RE = re.compile(
    r"\b(gpt-?[\d.]+\w*|claude-[\w.-]+|gemini[- ]?[\d.]+\w*|llama[- ]?\d\w*|"
    r"mistral[- ]\w+|opus|sonnet|haiku)\b",
    re.I,
)
OPENAPI_TOP = {
    "openapi", "info", "jsonSchemaDialect", "servers", "paths", "webhooks",
    "components", "security", "tags", "externalDocs",
}
HTTP_METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}


class Report:
    def __init__(self):
        self.items = []

    def error(self, where, msg):
        self.items.append(("ERROR", where, msg))

    def warn(self, where, msg):
        self.items.append(("WARN", where, msg))

    def count(self, level):
        return sum(1 for i in self.items if i[0] == level)


def strip_code(text):
    """Blank out fenced and inline code, keeping line numbers intact."""
    out, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
            out.append("")
        elif fenced:
            out.append("")
        else:
            out.append(re.sub(r"`[^`]*`", "", line))
    return out


def rel(root, p):
    return p.relative_to(root).as_posix()


def collect(root):
    files = []
    for d in DOC_DIRS:
        base = root / d
        if base.is_dir():
            for p in sorted(base.rglob("*")):
                r = rel(root, p)
                if p.is_file() and "__pycache__" not in r and not r.startswith(PRIVATE) and not r.endswith(".pyc"):
                    files.append(p)
    return files


def links_of(root, md):
    """Yield (line_no, raw_target, resolved_path) for links outside code."""
    for n, line in enumerate(strip_code(md.read_text(encoding="utf-8")), 1):
        for m in LINK_RE.finditer(line):
            target = m.group(1)
            if SCHEME_RE.match(target) or target.startswith("#"):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            base = root if target.startswith("/") else md.parent
            yield n, m.group(1), (base / target.lstrip("/")).resolve()


def check_links(root, files, rep):
    for md in (f for f in files if f.suffix == ".md"):
        if rel(root, md).startswith("ai/templates/"):
            continue  # templates contain placeholder links by design
        for n, raw, resolved in links_of(root, md):
            if not resolved.exists():
                rep.error(f"{rel(root, md)}:{n}", f"broken link: {raw}")


def check_index(root, files, rep):
    index = root / "docs" / "index.md"
    if not index.exists():
        rep.error("docs/index.md", "missing")
        return
    seen, queue = {index.resolve()}, [index]
    while queue:
        cur = queue.pop()
        if cur.suffix != ".md":
            continue
        for _, _, target in links_of(root, cur):
            if target.exists() and target not in seen and (root / "docs") in target.parents:
                seen.add(target)
                queue.append(target)
    for f in files:
        r = rel(root, f)
        if r.startswith("docs/") and f.resolve() not in seen:
            rep.error(r, "not reachable from docs/index.md (Index Policy)")


def check_names(root, files, rep):
    dirs = {p.parent for p in files}
    for d in dirs:
        for part in d.relative_to(root).parts:
            if not re.fullmatch(r"[a-z0-9_]+", part):
                rep.error(rel(root, d), "directory name must be lowercase snake_case")
    for f in files:
        r = rel(root, f)
        name = f.name
        if name in ("README.md", "index.md"):
            continue
        if r.startswith(JOURNAL_DIRS):
            m = DATED_RE.match(name)
            try:
                if not m:
                    raise ValueError
                date.fromisoformat(m.group(1))
            except ValueError:
                rep.error(r, "journal files (logs, prompts) must be named YYYY-MM-DD_slug.md with a valid date")
            continue
        if TIMESTAMP_RE.match(name):
            rep.error(r, "timestamp in file name")
        elif not SNAKE_RE.match(name):
            rep.error(r, "file name must be lowercase snake_case")


def check_headers(root, files, rep):
    for f in files:
        r = rel(root, f)
        if f.suffix != ".md" or r == "docs/index.md" or r.startswith("ai/templates/"):
            continue
        if r.startswith("docs/journal/logs/") and f.name != "README.md":
            continue
        head = "\n".join(f.read_text(encoding="utf-8").splitlines()[:15])
        if not (re.search(r"\bStatus:", head) and re.search(r"\bVisibility:", head)):
            rep.warn(r, "missing Status/Visibility header block")


def check_consistency(root, files, rep):
    java = defaultdict(list)
    for f in files:
        if f.suffix != ".md":
            continue
        r = rel(root, f)
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"\bJava\s+(\d{2})\b|javaVersion=(\d{2})", line):
                java[m.group(1) or m.group(2)].append(f"{r}:{n}")
            for m in re.finditer(r"/api/(?!v[\d{]|\*)", line):
                rep.warn(f"{r}:{n}", "API path without /api/v{n} version")
    if len(java) > 1:
        detail = "; ".join(f"{v} ({vs[0]}…)" for v, vs in sorted(java.items()))
        rep.warn("docs", f"mixed Java versions: {detail}")


def check_models(root, files, rep):
    models = root / "ai" / "models.md"
    profiles = set()
    if models.exists():
        profiles = set(re.findall(r"^\|\s*`([a-z-]+)`\s*\|", models.read_text(encoding="utf-8"), re.M))
    for f in files:
        r = rel(root, f)
        if not (f.suffix == ".md" and r.startswith("ai/")):
            continue
        text = f.read_text(encoding="utf-8")
        if r.startswith("ai/agents/"):
            m = re.search(r"Capability profile:(.*)", text)
            used = re.findall(r"`([a-z-]+)`", m.group(1)) if m else []
            if not used:
                rep.error(r, "agent must declare 'Capability profile:' (see ai/models.md)")
            for u in used:
                if u not in profiles:
                    rep.error(r, f"unknown capability profile '{u}'")
        if r != "ai/models.md":
            for n, line in enumerate(strip_code(text), 1):
                m = MODEL_RE.search(line)
                if m:
                    rep.warn(f"{r}:{n}", f"model name '{m.group(0)}': keep ai/ model-agnostic, name models only in ai/models.md")


def check_registry(root, files, rep):
    readme = root / "ai" / "README.md"
    if not readme.exists():
        return
    linked = {t for _, _, t in links_of(root, readme)}
    for f in files:
        r = rel(root, f)
        if r.startswith("ai/") and r != "ai/README.md" and f.resolve() not in linked:
            rep.error(r, "not registered in ai/README.md")


def resolve_ref(spec, ref):
    node = spec
    for part in ref.lstrip("#/").split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def walk_refs(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "$ref" and isinstance(v, str):
                yield v
            else:
                yield from walk_refs(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk_refs(v)


def check_openapi(root, files, rep):
    specs = [f for f in files if f.suffix in (".yaml", ".yml") and f.as_posix().find("/openapi/") >= 0]
    if not specs:
        return
    try:
        import yaml
    except ImportError:
        rep.warn("openapi", "PyYAML not installed: OpenAPI checks skipped (pip install pyyaml)")
        return
    for f in specs:
        r = rel(root, f)
        try:
            spec = yaml.safe_load(f.read_text(encoding="utf-8"))
        except yaml.YAMLError as e:
            rep.error(r, f"invalid YAML: {e}")
            continue
        if not isinstance(spec, dict) or not str(spec.get("openapi", "")).startswith("3.1"):
            rep.error(r, "'openapi' must be 3.1.x")
            continue
        for k in spec:
            if k not in OPENAPI_TOP and not str(k).startswith("x-"):
                rep.error(r, f"invalid root key '{k}' (metadata belongs under 'info')")
        for k in ("title", "version"):
            if k not in (spec.get("info") or {}):
                rep.error(r, f"info.{k} missing")
        for ref in walk_refs(spec):
            if ref.startswith("#") and resolve_ref(spec, ref) is None:
                rep.error(r, f"unresolved $ref {ref}")
        op_ids = set()
        for path, item in (spec.get("paths") or {}).items():
            if not path.startswith("/api/v"):
                rep.warn(r, f"path {path} is not under /api/v{{n}}")
            for method, op in (item or {}).items():
                if method not in HTTP_METHODS:
                    continue
                where = f"{r} {method.upper()} {path}"
                oid = op.get("operationId")
                if oid in op_ids:
                    rep.error(where, f"duplicate operationId {oid}")
                op_ids.add(oid)
                responses = op.get("responses") or {}
                if not responses:
                    rep.error(where, "no responses")
                for code, resp in responses.items():
                    if isinstance(resp, dict) and "$ref" in resp:
                        resp = resolve_ref(spec, resp["$ref"]) or {}
                    if str(code)[0] in "45" and "application/problem+json" not in (resp.get("content") or {}):
                        rep.error(where, f"{code} must use application/problem+json (API Guidelines §5)")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--strict", action="store_true", help="fail on warnings too")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    files = collect(root)
    rep = Report()
    for check in (check_links, check_index, check_names, check_headers, check_consistency,
                  check_models, check_registry, check_openapi):
        check(root, files, rep)

    for level, where, msg in sorted(rep.items, key=lambda i: (i[0] != "ERROR", i[1])):
        print(f"{level:5} {where}: {msg}")
    e, w = rep.count("ERROR"), rep.count("WARN")
    print(f"check_docs: {len(files)} files, {e} error(s), {w} warning(s)")
    sys.exit(1 if e or (args.strict and w) else 0)


if __name__ == "__main__":
    main()
