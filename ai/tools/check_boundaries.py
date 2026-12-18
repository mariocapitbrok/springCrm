#!/usr/bin/env python3
"""Check Java imports against the dependency rule (ADR-0001, architecture.md §3-4).

Usage: check_boundaries.py [--root PATH]

Python 3.8+, standard library only. Looks for any directory ending in
src/main/java/com/example/crm, so it works wherever the code ends up living.
With no Java sources it reports "nothing to check" and exits 0.

Rules (per file, by bounded context and layer):
  domain       may import only java.*, its own domain, and shared.
  application  must not import Spring, JPA/Hibernate, servlet, Jackson,
               MapStruct, Bean Validation, springdoc, or its own adapters/config.
               (@Transactional is a WARN: architecture.md §5 puts the
               transaction boundary on application services, §4 says Spring
               lives only in adapters/config. See ai/context.md open questions.)
  any context  must not import another bounded context (only shared is allowed).
  shared       must not import any bounded context.
  lombok       WARN in domain/application: ADR-0001 says "optional".

Exit code 1 when there is at least one ERROR.
"""
import argparse
import os
import re
import sys
from pathlib import Path

PKG = "com.example.crm"
IMPORT_RE = re.compile(r"^\s*import\s+(static\s+)?([\w.]+?)(\.\*)?\s*;")
SKIP_DIRS = {".git", "build", ".gradle", "node_modules", ".idea", "out"}
APP_DENY = (
    "org.springframework.", "jakarta.persistence.", "javax.persistence.", "org.hibernate.",
    "jakarta.servlet.", "javax.servlet.", "com.fasterxml.jackson.", "org.mapstruct.",
    "jakarta.validation.", "javax.validation.", "org.springdoc.", "io.swagger.",
)
TX = "org.springframework.transaction.annotation.Transactional"


def source_roots(root):
    for dirpath, dirnames, _ in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        p = Path(dirpath)
        if p.as_posix().endswith("src/main/java/" + PKG.replace(".", "/")):
            yield p
            dirnames[:] = []


def check_file(root, crm, f, out):
    parts = f.relative_to(crm).parts
    ctx = parts[0]
    layer = parts[1] if len(parts) > 2 else None
    where = f.relative_to(root).as_posix()
    for n, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        m = IMPORT_RE.match(line)
        if not m:
            continue
        imp = m.group(2)
        loc = f"{where}:{n}"

        if imp.startswith(PKG + "."):
            tail = imp[len(PKG) + 1:].split(".")
            other, other_layer = tail[0], (tail[1] if len(tail) > 2 else None)
            if ctx == "shared" and other != "shared":
                out.append(("ERROR", loc, f"shared kernel imports context '{other}': {imp}"))
            elif other not in (ctx, "shared"):
                out.append(("ERROR", loc, f"cross-context import '{ctx}' -> '{other}': {imp}"))
            elif other == ctx and layer == "domain" and other_layer in ("application", "adapters", "config"):
                out.append(("ERROR", loc, f"domain imports {other_layer}: {imp}"))
            elif other == ctx and layer == "application" and other_layer in ("adapters", "config"):
                out.append(("ERROR", loc, f"application imports {other_layer}: {imp}"))
            continue

        if layer in ("domain", "application") and imp.startswith("lombok."):
            out.append(("WARN", loc, f"lombok in {layer} (ADR-0001: optional): {imp}"))
        elif layer == "domain" and not imp.startswith("java."):
            out.append(("ERROR", loc, f"domain must depend only on java.*: {imp}"))
        elif layer == "application" and imp == TX:
            out.append(("WARN", loc, "@Transactional in application (architecture.md §5 vs §4: open question)"))
        elif layer == "application" and imp.startswith(APP_DENY):
            out.append(("ERROR", loc, f"framework type in application layer: {imp}"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    root = Path(ap.parse_args().root).resolve()

    out, n_files = [], 0
    for crm in source_roots(root):
        for f in sorted(crm.rglob("*.java")):
            if len(f.relative_to(crm).parts) > 1:
                n_files += 1
                check_file(root, crm, f, out)

    if n_files == 0:
        print("check_boundaries: no Java sources under src/main/java/com/example/crm, nothing to check")
        return
    for level, where, msg in sorted(out, key=lambda i: (i[0] != "ERROR", i[1])):
        print(f"{level:5} {where}: {msg}")
    errors = sum(1 for i in out if i[0] == "ERROR")
    print(f"check_boundaries: {n_files} files, {errors} error(s), {len(out) - errors} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
