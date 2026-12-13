#!/usr/bin/env python3
"""
Throwaway paper trees and checker runs.

Fixtures are written in the test that reads them, so a reader sees the flaw
beside the assertion. Test functions take no arguments, for the reason run.py
gives.

Stdlib only, 3.9+.
"""

import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
CHECK = os.path.join(SCRIPTS, "paper_check.py")
ENGINE = os.path.join(os.path.dirname(ROOT), "rabbit-writes", "scripts")

for entry in (SCRIPTS, ENGINE):
    if entry not in sys.path:
        sys.path.insert(0, entry)


def tree(files):
    """A temporary directory holding `files`, and its path."""
    holder = tempfile.TemporaryDirectory(prefix="rabbit-papers-")
    for rel, body in files.items():
        full = os.path.join(holder.name, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(body)
    return holder


def run(cwd, *args):
    return subprocess.run([sys.executable, CHECK] + list(args), cwd=cwd,
                          capture_output=True, text=True, encoding="utf-8")


def check(files, main="main.tex", *flags):
    """[(id, file, line)] of the structure and safety findings, unsuppressed."""
    with tree(files) as root:
        proc = run(root, main, "--json", "--no-voice", *flags)
        assert proc.returncode in (0, 1), proc.stderr
        payload = json.loads(proc.stdout)
    return [(f["id"], part["file"], f["line"])
            for part in payload["files"] for f in part["findings"]
            if f["band"] in ("structure", "safety") and "suppressed" not in f]


def ids(found):
    return {f[0] for f in found}
