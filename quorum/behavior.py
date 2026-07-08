"""Observable behavior — the target-agnostic unit of comparison.

Keel compared pure-function return values; that only works for pure functions. Quorum compares what a
program *observably does* on a scenario — exit code, stdout, and the files it wrote/changed. That's defined
for anything runnable: a CLI, an endpoint (via a curl scenario), a refactor (via its test command). Two
candidates "agree" on a scenario iff their observable behavior keys are equal.
"""

from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass, field

from keel import exec as _exec

_SKIP = ("/.git", "/.venv", "/__pycache__", "/node_modules")


def _snapshot(root_dir: str) -> dict:
    snap = {}
    for root, _dirs, files in os.walk(root_dir):
        if any(s in root for s in _SKIP):
            continue
        for f in files:
            p = os.path.join(root, f)
            rel = os.path.relpath(p, root_dir)
            try:
                snap[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
            except OSError:
                pass
    return snap


@dataclass
class Behavior:
    scenario: str
    exit_code: int
    stdout: str
    stderr: str = ""
    fs_delta: dict = field(default_factory=dict)   # relpath -> new content hash for changed/created files

    def key(self) -> tuple:
        """The comparable signature of what the candidate DID (stderr is diagnostic, not part of the key)."""
        return (self.exit_code, self.stdout.strip(), tuple(sorted(self.fs_delta.items())))

    def summary(self) -> str:
        out = self.stdout.strip().replace("\n", "\\n")
        if len(out) > 60:
            out = out[:57] + "…"
        fs = f" +{len(self.fs_delta)}file" if self.fs_delta else ""
        return f"exit={self.exit_code} out={out!r}{fs}"


def capture(candidate_dir: str, scenario_cmd: str, timeout: int = 60) -> Behavior:
    """Run one scenario against one candidate and record its observable behavior."""
    before = _snapshot(candidate_dir)
    r = _exec.run(candidate_dir, scenario_cmd, timeout=timeout)
    after = _snapshot(candidate_dir)
    delta = {k: v for k, v in after.items() if before.get(k) != v}
    return Behavior(scenario_cmd, r.exit_code, r.stdout, r.stderr, delta)
