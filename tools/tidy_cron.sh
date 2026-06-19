#!/usr/bin/env bash
# Cron-friendly wrapper.
# Example:
# 0 9 * * * /path/to/repo/tools/tidy_cron.sh >> /path/to/repo/tidy.log 2>&1

set -e

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

python tools/organize_repo.py --target demo_messy_repo
