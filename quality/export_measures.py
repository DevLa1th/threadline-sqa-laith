"""Save the SonarQube gate result and measures of the last analysis as JSON (evidence for the quality report).

Env: SONAR_URL (default http://localhost:9000), SONAR_TOKEN. Usage: python quality/export_measures.py <out.json>
"""

import base64
import json
import os
import sys
import urllib.parse
import urllib.request

URL = os.environ.get("SONAR_URL", "http://localhost:9000")
METRICS = ("coverage,line_coverage,duplicated_lines_density,ncloc,software_quality_reliability_rating,"
           "software_quality_security_rating,software_quality_maintainability_rating,software_quality_blocker_issues,"
           "software_quality_high_issues,security_hotspots,sqale_index")


def get(path: str, params: dict[str, str]) -> dict:
    auth = base64.b64encode((os.environ["SONAR_TOKEN"] + ":").encode()).decode()
    req = urllib.request.Request(f"{URL}{path}?{urllib.parse.urlencode(params)}", headers={"Authorization": "Basic " + auth})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def profile_evidence() -> dict:
    """For each rule we activate, show whether it is active in Sonar way and in our profile (proof the profile differs)."""
    with open(os.path.join(os.path.dirname(__file__), "quality-profile.json"), encoding="utf-8") as f:
        prof = json.load(f)
    profiles = get("/api/qualityprofiles/search", {"language": prof["language"]})["profiles"]
    keys = {p["name"]: p["key"] for p in profiles}
    builtin = next(p["key"] for p in profiles if p.get("isBuiltIn") and p.get("isDefault"))
    ours = keys[prof["name"]]

    def active(rule: str, qprofile: str) -> bool:
        found = get("/api/rules/search", {"rule_key": rule, "activation": "true", "qprofile": qprofile})
        return found["total"] > 0

    rules = {r["rule"]: {"in_sonar_way": active(r["rule"], builtin), "in_our_profile": active(r["rule"], ours)}
             for r in prof["activate"] + prof["deactivate"]}
    used = get("/api/qualityprofiles/search", {"project": "threadline", "language": prof["language"]})["profiles"]
    return {"project_uses": [p["name"] for p in used], "rules": rules}


def main() -> None:
    gate = get("/api/qualitygates/project_status", {"projectKey": "threadline"})["projectStatus"]
    measures = get("/api/measures/component", {"component": "threadline", "metricKeys": METRICS})["component"]["measures"]
    result = {"gate": gate["status"], "conditions": gate.get("conditions", []),
              "measures": {m["metric"]: m.get("value") for m in measures}, "profile": profile_evidence()}
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
