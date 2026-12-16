"""Create the SonarQube project, quality profile and quality gate from the files in quality/ ("gate as code").

Used in CI on a throw-away SonarQube container and on the local Compose instance. Standard library only.
Env: SONAR_URL (default http://localhost:9000), SONAR_ADMIN_PASSWORD (new admin password; SonarQube requires
at least 12 characters with upper and lower case, a digit and a special character), optional
NEW_CODE=previous_version to set the new-code definition (local instance). Prints a scanner token on stdout.
"""

import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

URL = os.environ.get("SONAR_URL", "http://localhost:9000")
HERE = Path(__file__).parent
PROJECT = "threadline"


def call(path: str, params: dict[str, str] | None = None, password: str = "admin", get: bool = False) -> dict:
    auth = base64.b64encode(f"admin:{password}".encode()).decode()
    data = None if get else urllib.parse.urlencode(params or {}).encode()
    query = "?" + urllib.parse.urlencode(params or {}) if get and params else ""
    req = urllib.request.Request(URL + path + query, data=data, headers={"Authorization": "Basic " + auth})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read()
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as err:
        raise SystemExit(f"{path} failed: {err.code} {err.read().decode()[:300]}") from err


def wait_until_up() -> None:
    for _ in range(90):
        try:
            with urllib.request.urlopen(URL + "/api/system/status", timeout=5) as resp:
                if json.load(resp).get("status") == "UP":
                    return
        except OSError:
            pass
        time.sleep(5)
    raise SystemExit("SonarQube did not start in time")


def main() -> None:
    wait_until_up()
    pw = os.environ["SONAR_ADMIN_PASSWORD"]
    try:  # first start only: replace the default admin password
        call("/api/users/change_password", {"login": "admin", "previousPassword": "admin", "password": pw})
    except SystemExit as first_error:
        try:  # fine if an earlier run already set this password
            call("/api/system/status", password=pw, get=True)
            call("/api/projects/search", {"projects": PROJECT}, pw, get=True)
        except SystemExit:
            raise SystemExit(f"cannot log in as admin: {first_error}") from None

    if not call("/api/projects/search", {"projects": PROJECT}, pw, get=True)["components"]:
        call("/api/projects/create", {"project": PROJECT, "name": "Threadline"}, pw)

    gate = json.loads((HERE / "quality-gate.json").read_text(encoding="utf-8"))
    names = [g["name"] for g in call("/api/qualitygates/list", password=pw, get=True)["qualitygates"]]
    if gate["name"] in names:
        call("/api/qualitygates/destroy", {"name": gate["name"]}, pw)
    call("/api/qualitygates/create", {"name": gate["name"]}, pw)
    for c in gate["conditions"]:
        call("/api/qualitygates/create_condition",
             {"gateName": gate["name"], "metric": c["metric"], "op": c["op"], "error": c["error"]}, pw)
    call("/api/qualitygates/select", {"gateName": gate["name"], "projectKey": PROJECT}, pw)

    prof = json.loads((HERE / "quality-profile.json").read_text(encoding="utf-8"))
    found = call("/api/qualityprofiles/search", {"language": prof["language"]}, pw, get=True)["profiles"]
    by_name = {p["name"]: p["key"] for p in found}
    key = by_name.get(prof["name"])
    if key is None:
        # The built-in default profile ("Sonar way"); its display name can differ between SonarQube versions.
        base = by_name.get(prof["copy_of"]) or next(
            (p["key"] for p in found if p.get("isBuiltIn") and p.get("isDefault")), None)
        if base is None:
            raise SystemExit(f"no built-in {prof['language']} profile; found: {[p['name'] for p in found]}")
        key = call("/api/qualityprofiles/copy", {"fromKey": base, "toName": prof["name"]}, pw)["key"]
    for r in prof["activate"]:
        call("/api/qualityprofiles/activate_rule", {"key": key, "rule": r["rule"]}, pw)
    for r in prof["deactivate"]:
        call("/api/qualityprofiles/deactivate_rule", {"key": key, "rule": r["rule"]}, pw)
    call("/api/qualityprofiles/add_project",
         {"language": prof["language"], "qualityProfile": prof["name"], "project": PROJECT}, pw)

    if os.environ.get("NEW_CODE") == "previous_version":
        call("/api/new_code_periods/set", {"project": PROJECT, "type": "PREVIOUS_VERSION"}, pw)

    token = call("/api/user_tokens/generate", {"name": f"scan-{int(time.time())}"}, pw)["token"]
    print(token)
    print("bootstrap done: project, profile and gate applied", file=sys.stderr)


if __name__ == "__main__":
    main()
