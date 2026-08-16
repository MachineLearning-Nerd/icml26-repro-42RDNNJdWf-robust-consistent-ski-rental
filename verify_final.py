#!/usr/bin/env python3
"""Fail-closed checks for the normalized ski-rental audit surface."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CANONICAL_EMAIL = "37579156+MachineLearning-Nerd@users.noreply.github.com"
FINAL_REPO = "https://github.com/MachineLearning-Nerd/icml26-robust-consistent-ski-rental-audit"
REQUIRED_FILES = {
    "README.md",
    "STATUS.md",
    "CLAIM_EVIDENCE.md",
    "SOURCE_AUDIT.md",
    "BRANCH_AUDIT.md",
    "ENVIRONMENT.md",
    "AUTHOR_THANK_YOU.md",
    "CITATION.cff",
    "claims.json",
    "REPORT.md",
    "EVIDENCE_MANIFEST.json",
    "repro/outputs/claim5_primary.json",
    "repro/outputs/claim5_independent.json",
}


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def main() -> int:
    failures: list[str] = []

    for path in sorted(REQUIRED_FILES):
        if not (ROOT / path).is_file():
            failures.append(f"missing required file: {path}")

    try:
        claims = json.loads((ROOT / "claims.json").read_text())
        if claims.get("overall_status") != "PARTIAL_REPRODUCTION":
            failures.append("claims.json has the wrong overall status")
        if len(claims.get("claims", [])) != 5:
            failures.append("claims.json must contain five claims")
        if claims.get("claims", [{}])[-1].get("status") != "FALSIFIED_AS_STATED":
            failures.append("C5 is not marked FALSIFIED_AS_STATED")
    except Exception as exc:
        failures.append(f"claims.json is invalid: {exc}")

    try:
        manifest = json.loads((ROOT / "EVIDENCE_MANIFEST.json").read_text())
        for path, expected in manifest.get("files", {}).items():
            target = ROOT / path
            if not target.is_file():
                failures.append(f"manifest file missing: {path}")
                continue
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
            if actual != expected:
                failures.append(f"manifest hash mismatch: {path}")
    except Exception as exc:
        failures.append(f"EVIDENCE_MANIFEST.json is invalid: {exc}")

    readme = (ROOT / "README.md").read_text()
    if FINAL_REPO not in readme:
        failures.append("README does not contain the final repository URL")

    ledger = (ROOT / "CLAIM_EVIDENCE.md").read_text()
    for missing_reference in (
        "repro/src/core.py",
        "repro/src/verify.py",
        "outputs/verdict.json",
    ):
        if missing_reference not in ledger:
            failures.append(f"ledger does not disclose missing reference: {missing_reference}")

    try:
        refs = set(
            git("for-each-ref", "--format=%(refname:short)", "refs/heads", "refs/remotes")
            .splitlines()
        )
        branches = {
            ref.removeprefix("origin/")
            for ref in refs
            if ref not in {"origin", "origin/HEAD"}
        }
        branches.discard("HEAD")
        if branches != {"main"}:
            failures.append(f"expected only main, found: {sorted(branches)}")
        if any("orx" in ref for ref in branches):
            failures.append("legacy orx ref remains")
    except Exception as exc:
        failures.append(f"could not inspect Git refs: {exc}")

    try:
        log = git("log", "--all", "--format=%an%x00%ae%x00%cn%x00%ce%x00%B%x1e")
        for record in log.split("\x1e"):
            fields = record.split("\x00", 4)
            if len(fields) < 5 or not fields[0].strip():
                continue
            author_name, author_email, committer_name, committer_email, message = fields
            if author_email.strip() != CANONICAL_EMAIL or committer_email.strip() != CANONICAL_EMAIL:
                failures.append(
                    "non-canonical identity: "
                    f"{author_name.strip()} <{author_email.strip()}> / "
                    f"{committer_name.strip()} <{committer_email.strip()}>"
                )
            if "Co-Authored-By:" in message:
                failures.append("co-author trailer found")
    except Exception as exc:
        failures.append(f"could not inspect commit history: {exc}")

    try:
        primary = json.loads((ROOT / "repro/outputs/claim5_primary.json").read_text())
        independent = json.loads((ROOT / "repro/outputs/claim5_independent.json").read_text())
        if primary.get("status") != "FALSIFIED_AS_STATED":
            failures.append("primary C5 output has the wrong status")
        if independent.get("status") != "FALSIFIED_AS_STATED":
            failures.append("independent C5 output has the wrong status")
        if primary.get("baseline_cells_matching_table") != 10:
            failures.append("primary C5 output does not match all ten baseline cells")
        if independent.get("baseline_cells_matching_table") != 10:
            failures.append("independent C5 output does not match all ten baseline cells")
    except Exception as exc:
        failures.append(f"C5 output is invalid: {exc}")

    if failures:
        print("FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("PASS")
    print("overall=PARTIAL_REPRODUCTION")
    print("claims=5")
    print("branches=main")
    print("c5_outputs=FALSIFIED_AS_STATED,FALSIFIED_AS_STATED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
