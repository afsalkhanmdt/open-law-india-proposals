import datetime as dt
import json
import os
import re
import time
from pathlib import Path

root = Path("records")
root.mkdir(exist_ok=True)
errors = set()


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def finish():
    for problem in sorted(errors):
        print(problem)
    if errors:
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            print("exceptions=" + str(len(errors)) + " exceptions. " +
                  " | ".join(sorted(errors))[:3500], file=out)
    print(len(list(root.glob("*.json"))), "records")


def retry(fn):
    for i in range(3):
        try:
            return fn()
        except Exception:
            if i == 2:
                raise
            time.sleep(3 * 2**i)


import subprocess


def pages(path):
    for page in range(1, 101):
        url = "repos/" + os.environ["GITHUB_REPOSITORY"] + path + f"&page={page}&per_page=100"
        rows = retry(lambda: json.loads(subprocess.check_output(["gh", "api", url])))
        yield from rows
        if len(rows) < 100:
            return
    raise RuntimeError("Pagination limit")


known = {int(p.stem): json.loads(p.read_text()) for p in root.glob("*.json")}
seen = set()
for p in pages("/pulls?state=all&base=main&sort=created&direction=asc"):
    n = p["number"]
    seen.add(n)
    old = known.get(n, {})
    tagged = p["title"].startswith("[Public Law Proposal]") or any(
        label["name"] == "public-law-proposal" for label in p["labels"])
    if not tagged and not old:
        continue
    state = "merged" if p["merged_at"] else p["state"] if tagged else "unlisted"
    sha = p["head"]["sha"]
    record = dict(old, number=n, title=p["title"], html_url=p["html_url"],
                  created_at=p["created_at"], state=state, sha=sha)
    if state == "open":
        if old.get("sha") != sha or old.get("state") != "open":
            files = [f for f in pages(f"/pulls/{n}/files?") if f["status"] != "removed"
                     and re.fullmatch(r"proposals/india/[^/]+\.md", f["filename"])]
            if len(files) != 1 or not p["head"]["repo"]:
                errors.add(f"Cannot identify draft PR {n}")
                continue
            record.update(path=files[0]["filename"], repo=p["head"]["repo"]["full_name"],
                          blob=files[0]["sha"])
        if any(k != n and v["state"] == "open" and
               (v["path"] == record["path"] or v["blob"] == record["blob"] or
                v["title"].casefold() == record["title"].casefold()) for k,v in known.items()):
            errors.add(f"Possible duplicate PR {n}")
            continue
    if old != record:
        record["changed"] = p["closed_at"] or (p["updated_at"] if old else p["created_at"])
        known[n] = record
        save(root / f"{n}.json", record)
if known.keys() - seen:
    raise RuntimeError("Incomplete proposal list")
finish()
