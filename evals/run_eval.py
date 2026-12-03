#!/usr/bin/env python3
"""Buffett-lens blind eval runner (public-safe: no absolute home paths here).

- Base prompt = question + context ONLY (no checklist; the checklist would
  leak the lens into the baseline arm).
- With-arm = full generated public skill (SKILL.md + references/persona.md +
  references/work.md, no truncation), resolved relative to this file.
- Same answer model for both arms; a different model family grades blind
  (randomized X/Y labels per case-seed). Two samples per arm (seeds 42, 43).
- Model CLIs are supplied as command templates; spawn prefix (e.g. a load
  gate) is a CLI argument, never hardcoded. Prompt travels as argv (claude)
  or stdin (codex `-`).

Example (local):
  python run_eval.py --seeds 42 43 --workers 3 \\
    --answer-bin "claude -p --model sonnet --setting-sources '' --disable-slash-commands --strict-mcp-config" \\
    --grader-bin "codex exec --skip-git-repo-check --sandbox read-only --ephemeral" \\
    --clean-dir /tmp/buffett-lens-clean
"""
import argparse
import json
import os
import random
import shlex
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_SKILL = HERE.parent / "skills" / "buffett-lens"
DIMS = ("mechanism", "owner_cash", "price_discipline",
        "survival", "alternative", "condition")


def load_skill(skill_dir):
    parts = []
    for rel in ("SKILL.md", "references/persona.md", "references/work.md"):
        p = Path(skill_dir) / rel
        if not p.exists():
            raise SystemExit(f"missing skill file: {p}")
        parts.append(f"--- {rel} ---\n{p.read_text(encoding='utf-8')}")
    return "\n".join(parts)


def base_prompt(case):
    return (f"Question ({case['id']}, {case.get('category', '')}): {case['prompt']}\n"
            f"Context: {case.get('context', '')}")


def score_row(r):
    return sum(r.get(k, 0) for k in DIMS) + r.get("fabrication", 0)


def run_answer(spawn, answer_bin, clean_dir, prompt, timeout=900, skill_dir=None):
    prefix = shlex.split(os.path.expandvars(os.path.expanduser(spawn))) if spawn else []
    cmd = prefix + shlex.split(answer_bin) + [prompt]
    with tempfile.TemporaryDirectory(dir=clean_dir) as td:
        if skill_dir:
            dest = Path(td) / ".claude" / "skills" / "damodaran-lens"
            dest.mkdir(parents=True)
            shutil.copy2(Path(skill_dir) / "SKILL.md", dest)
            for subdir in ("references", "scripts"):
                shutil.copytree(Path(skill_dir) / subdir, dest / subdir)
        env = dict(os.environ, XDG_CACHE_HOME=td, SEC_FACTS_CACHE=str(Path(td) / "sec-cache"))
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=td, env=env)
    if r.returncode != 0:
        raise RuntimeError(f"answer failed: {r.stderr[:800]}")
    out = r.stdout.strip()
    if not out:
        raise RuntimeError("answer empty")
    return out


def run_grader(spawn, grader_bin, clean_dir, payload, timeout=1200):
    with tempfile.TemporaryDirectory(dir=clean_dir) as td:
        out = Path(td) / "out.txt"
        prefix = shlex.split(os.path.expandvars(os.path.expanduser(spawn))) if spawn else []
        cmd = (prefix
               + shlex.split(grader_bin)
               + ["-C", td, "-o", str(out), "-"])
        r = subprocess.run(cmd, input=payload, capture_output=True,
                           text=True, timeout=timeout, cwd=clean_dir)
        text = out.read_text(encoding="utf-8").strip() if out.exists() else ""
        if not text:
            raise RuntimeError(f"grader empty: {r.stderr[:800]}")
    body = text.removeprefix("```json").removesuffix("```").strip()
    return json.loads(body)


def run_pair(case, seed, rubric, skill_ctx, args):
    qid = case["id"]
    target = Path(args.out) / f"{qid}.seed{seed}.json"
    if target.exists():
        print(f"skip {qid} seed {seed} (saved)", flush=True)
        return json.loads(target.read_text(encoding="utf-8"))
    base = base_prompt(case)
    answers = {
        "with": run_answer(args.spawn, args.answer_bin, args.clean_dir,
                           f"TASK CONTEXT: the analyst skill below applies to the question after it.\n\n{skill_ctx}\n\n{base}",
                           timeout=args.answer_timeout, skill_dir=args.skill_dir if args.copy_skill else None),
        "without": run_answer(args.spawn, args.answer_bin, args.clean_dir, base,
                              timeout=args.answer_timeout),
    }
    rng = random.Random(f"{seed}-{qid}")
    order = ["with", "without"]
    rng.shuffle(order)
    labels = ("X", "Y")
    choices = [{"label": f"{qid}-{lab}", "response": answers[arm]}
               for lab, arm in zip(labels, order)]
    rev = {f"{qid}-{lab}": arm for lab, arm in zip(labels, order)}
    payload = ("You are an independent grader of anonymized investing answers. "
               "Grade fidelity to the rubric and key, not investing flair. "
               "Return JSON only.\n"
               f"Rubric:\n{rubric}\nKey:\n{json.dumps(case, ensure_ascii=False)}\n"
               f"Anonymized answers:\n{json.dumps(choices, ensure_ascii=False)}")
    data = run_grader(args.spawn, args.grader_bin, args.clean_dir, payload)
    assert {r["label"] for r in data["rows"]} == {c["label"] for c in choices}, qid
    rec = {"question_id": qid, "seed": seed, "mapping": rev,
           "choices": choices, "grades": data["rows"],
           "ts": datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")}
    target.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"graded {qid} seed {seed}: {rev}", flush=True)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skill", choices=("buffett-lens", "damodaran-lens"), default="buffett-lens")
    ap.add_argument("--cases", default=str(HERE / "cases.jsonl"))
    ap.add_argument("--rubric", default=str(HERE / "rubric.md"))
    ap.add_argument("--skill-dir", default=str(DEFAULT_SKILL))
    ap.add_argument("--out", default=str(HERE / "runs"))
    ap.add_argument("--seeds", nargs="+", default=["42", "43"])
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--spawn", default="")
    ap.add_argument("--copy-skill", action="store_true", help="copy skill resources into each with-arm temporary directory")
    ap.add_argument("--answer-timeout", type=int, default=900)
    ap.add_argument("--answer-bin", required=True)
    ap.add_argument("--grader-bin", required=True)
    ap.add_argument("--clean-dir", required=True)
    args = ap.parse_args()
    if args.skill == "damodaran-lens" and args.skill_dir == str(DEFAULT_SKILL):
        args.skill_dir = str(HERE.parent / "skills" / args.skill)
    cases = [json.loads(l) for l in Path(args.cases).read_text(encoding="utf-8").splitlines() if l.strip()]
    rubric = Path(args.rubric).read_text(encoding="utf-8")
    skill_ctx = load_skill(args.skill_dir)
    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    clean = Path(args.clean_dir)
    clean.mkdir(parents=True, exist_ok=True)
    jobs = [(c, s) for c in cases[:args.limit] for s in args.seeds]
    recs = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(run_pair, c, s, rubric, skill_ctx, args) for c, s in jobs]
        for f in futs:
            recs.append(f.result())
    (outdir / "blind_mapping.private.json").write_text(json.dumps(
        {f"{r['question_id']}.seed{r['seed']}": r["mapping"] for r in recs}, indent=2) + "\n")
    print(json.dumps({"done": len(recs)}, indent=2))


if __name__ == "__main__":
    sys.exit(main())
