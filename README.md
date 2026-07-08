# Quorum — verify autonomous coding work by independent agreement + human intent

Keel proves a final artifact against a **human-authored formal oracle** — which only exists for pure
functions, and just moves the human from reviewing code to authoring specs. **Quorum removes the oracle
requirement.** It manufactures justified confidence from *structure*, on the **observable behavior** of
arbitrary programs (multi-file, I/O, refactors — not just `add(a,b)`):

1. **Independent re-derivation** — N independent Claude Code solvers; cross-execute them; **agreement is the
   emergent oracle**, divergence is a witness. No oracle authored.
2. **Confirmed-example intent** — divergences become concrete yes/no questions; the human *confirms* (≪
   authoring) → a signed, tamper-evident golden oracle rooted in intent.
3. **Grounded adversarial judge** — a panel attacks the consensus; only a **runnable failing probe** counts
   — catches the shared (correlated) bug that agreement alone can't.

**Verdict** carries its confidence basis: **CERTIFIED** (agree ∧ confirmed ∧ judge-survived) ·
**ESCALATE** (a precise question, never a guess) · **REFUTED** (a shared defect). Keel's formal ladder is
demoted to a **leaf** — best-in-class where a target really is a pure function. Runs in-session on the
subscription (`claude -p`), no API key.

See [`docs/design.md`](docs/design.md) — including the honest residual (correlated model bias) and why it's
softer than Keel's oracle ceiling (it escalates rather than silently certifying).

```
quorum run <repo> --goal "<task>"     # autonomous: N solvers -> agreement -> justified verdict
```

Status: pipeline built + tested (S0–S4); tests/ are per-pillar scoreboards; scripts/capstone.py runs the
whole frame on a real ambiguous task with a live human decision.
