#!/usr/bin/env python3
"""Exercise v3.40.2 release-specific checks against a disposable v3.39.1 worker checkout."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check_cases(report, expected_failures):
    root = ET.parse(report).getroot()
    cases = root.findall(".//testcase")
    require(len(cases) == 6, "Expected six test cases")
    failures = {}
    for case in cases:
        require(case.find("error") is None and case.find("skipped") is None,
                f"Unexpected error or skip: {case.attrib}")
        failure = case.find("failure")
        if failure is not None:
            failures[case.attrib["name"]] = failure.text or ""
    require(set(failures) == set(expected_failures), f"Unexpected failed cases: {list(failures)}")
    for name, prior_lines in expected_failures.items():
        detail = failures[name]
        require("unmarked_weak_hash_calls(TARGET.read_text()) == []" in detail
                and f"assert {prior_lines} == []" in detail, f"Unexpected cause for {name}: {detail}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path, help="public aget repository at v3.40.2")
    parser.add_argument("old_worker", type=Path, help="public worker repository at v3.39.1")
    parser.add_argument("new_worker", type=Path, help="public worker repository at v3.40.2")
    parser.add_argument("output", type=Path, help="new disposable output directory")
    args = parser.parse_args()
    core, old, new, folder = (p.resolve() for p in (args.core, args.old_worker, args.new_worker, args.output))
    env = os.environ.copy()
    env.pop("GIT_CONFIG_COUNT", None)
    env.pop("PYTHONOPTIMIZE", None)
    require(sys.flags.optimize == 0, "Use normal Python with assertions enabled")
    records = []

    def run(command, cwd, expected=0):
        result = subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True, check=False)
        records.append({"command": command, "cwd": str(cwd), "exit": result.returncode,
                        "stdout": result.stdout, "stderr": result.stderr})
        (folder / "commands.json").write_text(json.dumps(records, indent=2) + "\n")
        if result.returncode != expected:
            raise RuntimeError(f"Expected {expected}, got {result.returncode}: {command}\n{result.stdout}\n{result.stderr}")
        return result.stdout

    folder.mkdir(parents=True)
    pins = ((core, "9f9400043656bdb69db707cba0bd1afbf0fb366a"),
            (old, "212090321c27044b8adebcc5eff9f1bee5174e29"),
            (new, "1394d88672d714a200d458c70957bc4407efaa7a"))
    for checkout, pin in pins:
        require(run(["git", "rev-parse", "HEAD"], checkout).strip() == pin, f"Wrong revision: {checkout}")
        require(not run(["git", "status", "--porcelain"], checkout).strip(), f"Dirty checkout: {checkout}")
    receiver = folder / "receiver"
    run(["git", "clone", "--no-hardlinks", "--quiet", str(old), str(receiver)], folder)
    # This is an isolated teaching checkout. No migration command will launch agents or push changes.
    run(["git", "remote", "remove", "origin"], receiver)
    kit = core / "scripts/migration_kit"
    release = core / "DEPLOYMENT_SPEC_v3.40.2.yaml"
    paths = ("scripts/fleet_scope.py", "scripts/sync_checker.py")
    tests = ("tests/test_fleet_scope_weak_hash_b324.py", "tests/test_sync_checker_weak_hash_b324.py")
    cmd = [sys.executable, "-B", str(kit / "release_checks_declared.py"), str(release)]
    for test in tests:
        cmd.extend(["--validation", f"python3 -m pytest -q {test}"])
    declarations = json.loads(run(cmd, folder))
    rows = {r["id"]: r for r in declarations["mandatory_changes"]}
    declared = [rows[f"M-3.40-{n}"] for n in (1, 2)]
    require(tuple(r["source_tests"][0] for r in declared) == tests, "Declared source test paths mismatch")
    require(all(r["explicitly_selected"]["source_tests"] == r["source_tests"] for r in declared),
            "Explicit selection differs from declared tests")
    scan = json.loads(run([sys.executable, "-B", str(kit / "member_scan_declared.py"), str(receiver), "--json"], folder))
    require(scan["status"] == "scan declared", "Expected a declared receiver CI scan")
    (folder / "release-checks.json").write_text(json.dumps(declarations, indent=2) + "\n")
    (folder / "declared-scan.json").write_text(json.dumps(scan, indent=2) + "\n")
    for test in tests:
        shutil.copyfile(new / test, receiver / test)
    pytest_cmd = [sys.executable, "-B", "-m", "pytest", "-p", "no:cacheprovider", f"--basetemp={folder / 'pytest-tmp'}", "-q", *tests]
    before_report = folder / "before.xml"
    before = run([*pytest_cmd, f"--junitxml={before_report}"], receiver, expected=1)
    require("2 failed" in before and "4 passed" in before, before)
    check_cases(before_report, {
        "test_template_fleet_scope_has_no_unmarked_weak_hash": "[92]",
        "test_sync_checker_has_no_unmarked_weak_hash": "[46, 48]",
    })
    for path, row in zip(paths, declared):
        expected = row["payload_sha256"][path]
        payload = new / path
        require(hashlib.sha256(payload.read_bytes()).hexdigest() == expected, f"Wrong source hash: {path}")
        shutil.copyfile(payload, receiver / path)
        require(hashlib.sha256((receiver / path).read_bytes()).hexdigest() == expected, f"Wrong receiver hash: {path}")
    after_report = folder / "after.xml"
    after = run([*pytest_cmd, f"--junitxml={after_report}"], receiver)
    require("6 passed" in after, after)
    check_cases(after_report, {})
    broken = folder / "malformed-spec.yaml"
    broken.write_text("mandatory_changes: [\n")
    run([sys.executable, "-B", str(kit / "release_checks_declared.py"), str(broken)], folder, expected=2)
    print("Declared release rows:", ", ".join(r["id"] for r in declared))
    print("Receiver CI observation:", scan["status"])
    print("Before applying two release files: 2 failed, 4 passed")
    print("Expected failing cases and reasons verified: 2 of 2")
    print("After applying two release files: 6 passed")
    print("Malformed release declaration: rejected (exit 2)")
    print("PASS: both declared payload hashes matched; behavior tests passed on the disposable receiver.")
    (folder / "commands.json").write_text(json.dumps(records, indent=2) + "\n")


if __name__ == "__main__":
    main()
