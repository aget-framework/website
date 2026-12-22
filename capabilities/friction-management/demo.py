#!/usr/bin/env python3
"""Run the released friction capture, triage, review and weekly-render commands on a synthetic fleet."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path, help="public aget repository at v3.40.0")
    parser.add_argument("output", type=Path, help="new disposable output directory outside any repository")
    args = parser.parse_args()
    core, folder = args.core.resolve(), args.output.resolve()
    env = os.environ.copy()
    env.pop("GIT_CONFIG_COUNT", None)
    env.pop("AGET_FRICTION_CUSTODY", None)
    env["AGET_FRICTION_STATE"] = str(folder / "state")
    commands = []

    def run(command, cwd, expected=0, payload=None):
        result = subprocess.run(command, cwd=cwd, env=env, text=True, input=payload,
                                capture_output=True, check=False)
        commands.append({"command": command, "cwd": str(cwd), "exit": result.returncode})
        if result.returncode != expected:
            raise RuntimeError(f"Expected {expected}, got {result.returncode}: {command}\n{result.stdout}\n{result.stderr}")
        return result.stdout

    pin = run(["git", "rev-parse", "HEAD"], core).strip()
    assert pin == "5cda1eecd4bc0f3714f3216a8df8254cb6195f39", "Use the public v3.40.0 tag"
    folder.mkdir(parents=True)
    report_dir = folder / "reports"
    report_dir.mkdir()
    scripts = core / "scripts"

    def member(name):
        root = folder / name
        (root / "scripts").mkdir(parents=True)
        for name in ("capture_friction.py", "friction_review_ext.py"):
            shutil.copyfile(scripts / name, root / "scripts" / name)
        (root / ".gitignore").write_text("sessions/\n.aget/logs/\n")
        run(["git", "init", "-q"], root)
        run(["git", "add", "--", "scripts", ".gitignore"], root)
        run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
             "-c", "commit.gpgsign=false", "commit", "-qm", "Isolated synthetic member"], root)
        return root

    alpha, beta = member("alpha"), member("beta")
    inventory = folder / "fleet.json"
    inventory.write_text(json.dumps({"members": [{"name": "alpha", "location": "alpha"},
                                                  {"name": "beta", "location": "beta"}],
                                     "record": str(folder / "custody"), "fleet": "friction-example"}))

    def capture(root, event, note):
        payload = json.dumps({"session_id": "synthetic-session", "event_id": event,
                              "prompt": f"record friction: {note}"})
        out = run([sys.executable, "-B", "scripts/capture_friction.py"], root, payload=payload)
        match = re.search(r"capture-id: ([0-9a-f]{32})", out)
        if not match:
            raise RuntimeError(out)
        return match.group(1)

    def triage(root, key, value_class, cause, *options):
        run([sys.executable, "-B", "scripts/friction_review_ext.py", "triage", "--root", str(root),
             key, value_class, cause, *options], root)

    def capture_sorted(root, event, note, value_class, cause, *options):
        key = capture(root, event, note)
        triage(root, key, value_class, cause, *options)
        return key

    capture_sorted(alpha, "a0", "Repeated setup one", "avoidable", "repeat-setup")
    first_key = capture_sorted(alpha, "a1", "Repeated setup two", "avoidable", "repeat-setup")
    assert capture(alpha, "a1", "Repeated setup two") == first_key
    capture_sorted(alpha, "a2", "Approval before consequential action", "structural-healthy",
                   "approval-review", "--outside-reach")
    capture_sorted(beta, "b0", "Tool stalled one", "avoidable", "tool-stall")
    pending = capture(beta, "b1", "Tool stalled two")

    def review(label, expected, baseline=False):
        cmd = [sys.executable, "-B", str(scripts / "friction_review_ext.py"), "review", str(inventory)]
        if baseline:
            cmd.append("--baseline")
        result = json.loads(run(cmd, folder, 0 if expected == "COMPLETE" else 2))
        assert result["status"] == expected, result
        (folder / f"{label}.json").write_text(json.dumps(result, indent=2) + "\n")
        return result

    def render(label, date, expected, previous=None):
        cmd = [sys.executable, "-B", str(scripts / "friction_weekly_report_ext.py"), "render",
               str(folder / f"{label}.json"), "--date", date, "--draft", "--note",
               "Constructed example; report dates are fixture labels.", "--out-dir", str(report_dir)]
        if previous:
            cmd.extend(["--previous", str(report_dir / f"weekly_friction_report_{previous}.json")])
        run(cmd, folder, 0 if expected == "COMPLETE" else 1)
        data = json.loads((report_dir / f"weekly_friction_report_{date}.json").read_text())
        assert data["state"] == expected
        return data

    review("unstarted", "UNAVAILABLE")
    baseline = review("baseline", "INCOMPLETE", baseline=True)
    render("baseline", "2026-12-01", "INCOMPLETE")
    week1 = review("week1", "COMPLETE")
    report1 = render("week1", "2026-12-08", "COMPLETE", "2026-12-01")
    assert report1["order"][0]["cause"] == "repeat-setup" and report1["order"][0]["frequency"] == 2
    assert any(row["capture_id"] == pending for row in report1["pending"])
    triage(beta, pending, "avoidable", "tool-stall")
    capture_sorted(beta, "b2", "Tool stalled three", "avoidable", "tool-stall")
    week2 = review("week2", "COMPLETE")
    report2 = render("week2", "2026-12-15", "COMPLETE", "2026-12-08")
    assert report2["order"][0]["cause"] == "tool-stall" and report2["order"][0]["frequency"] == 3
    ledger = beta / ".aget/logs/friction_ledger.jsonl"
    saved = folder / "saved-ledger.jsonl"
    ledger.rename(saved)
    try:
        missing = review("missing", "INCOMPLETE")
        report_missing = render("missing", "2026-12-22", "INCOMPLETE", "2026-12-15")
        assert report_missing["coverage"]["unavailable"] == ["beta"]
    finally:
        saved.rename(ledger)
    print("Before baseline: UNAVAILABLE")
    print("Baseline:", baseline["status"])
    print("First follow-up:", week1["status"], "leader:", report1["order"][0]["cause"])
    print("Second follow-up:", week2["status"], "leader:", report2["order"][0]["cause"])
    print("Missing member:", missing["status"], report_missing["coverage"]["unavailable"])
    print("PASS: repeat delivery recovered its ID; pending item visible; rank changed; missing ledger named.")
    (folder / "commands.json").write_text(json.dumps(commands, indent=2) + "\n")


if __name__ == "__main__":
    main()
