#!/usr/bin/env python3
"""Pre-render: set the book date to the last commit date (falls back to today)."""
import datetime, subprocess

try:
    day = subprocess.run(["git", "log", "-1", "--format=%cs"], capture_output=True,
                         text=True, check=True).stdout.strip()
    datetime.date.fromisoformat(day)
except Exception:  # no git history, e.g. a source tarball
    day = datetime.date.today().isoformat()
open("_date.yml", "w").write(f'book:\n  date: "{day}"\n')
