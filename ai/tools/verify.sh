#!/usr/bin/env bash
# Run every check that applies to the current state of the repository.
#
#   ai/tools/verify.sh [docs|code|all] [--strict]
#
#   docs   documentation checks only (always available, seconds)
#   code   architecture boundary check + Gradle `check` (skipped until a Gradle wrapper exists)
#   all    both (default)
#
# --strict is forwarded to check_docs.py and turns its warnings into failures.
# Gradle `check` includes tests; E2E tests need Docker for Testcontainers.
set -u
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
root="$(cd "$here/../.." && pwd)"
cd "$root" || exit 2

scope="all"
case "${1:-}" in docs|code|all) scope="$1"; shift ;; esac

status=0
if [ "$scope" != "code" ]; then
  echo "== docs =="
  python3 "$here/check_docs.py" "$@" || status=1
fi
if [ "$scope" != "docs" ]; then
  echo "== architecture boundaries =="
  python3 "$here/check_boundaries.py" || status=1
  echo "== build and tests =="
  if [ -x ./gradlew ]; then
    ./gradlew check || status=1
  else
    echo "skipped: no ./gradlew yet (no code in the repository)"
  fi
fi
exit "$status"
