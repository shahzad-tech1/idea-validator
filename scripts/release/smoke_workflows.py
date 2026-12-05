"""Exercise running HTTP services from signup through both completed workflows."""

import argparse
import json
import time
from uuid import uuid4

import httpx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    args = parser.parse_args()
    with httpx.Client(base_url=args.base_url, timeout=25) as client:
        response = client.post("/auth/register", json={
            "email": f"workflow-{uuid4().hex}@example.invalid", "password": uuid4().hex,
        })
        response.raise_for_status()
        client.headers["Authorization"] = "Bearer " + response.json()["token"]
        profile_response = client.put("/profile", json={"skills": ["Python"], "hours_per_week": 10,
                                                        "weeks_available": 8, "team_size": 1})
        profile_response.raise_for_status()
        profile = profile_response.json()
        reports = []
        for kind in ("discover", "validate"):
            response = client.post(f"/{kind}", json={
                "profile": profile,
                "idea" if kind == "validate" else "niche_wish": "privacy-first document research tools",
            })
            response.raise_for_status()
            run_id = response.json()["run_id"]
            deadline = time.monotonic() + 170
            while time.monotonic() < deadline:
                response = client.get(f"/runs/{run_id}")
                response.raise_for_status()
                run = response.json()
                if run["status"] in ("completed", "failed"):
                    break
                time.sleep(0.5)
            if run["status"] != "completed" or not run.get("result", {}).get("ideas"):
                raise SystemExit(f"{kind} did not complete: {run.get('error') or run['status']}")
            for idea in run["result"]["ideas"]:
                assert len(idea["verdict"]["scores"]) == 6
                assert idea["verdict"]["run_id"] == run_id
            events = client.get(f"/runs/{run_id}/events")
            events.raise_for_status()
            assert "event: completed" in events.text
            reports.append({"workflow": kind, "status": run["status"],
                            "verdicts": [item["verdict"]["verdict"] for item in run["result"]["ideas"]],
                            "evidence": len(run["result"]["evidence"])})
        print(json.dumps(reports, indent=2))


if __name__ == "__main__":
    main()
