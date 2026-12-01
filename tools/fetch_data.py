#!/usr/bin/env python3
"""Generate the site's data files before the Jekyll build.

Writes:
  _data/writing.json  BenixOS posts from the dlockamy.com build log
  _data/changes.json  recent commits on the default branch of public repos

Only public repositories are read. The repo list is fixed below on purpose:
the core benixos/benixos repo is private, and benixos/apt stays off the site
while the launch gate is closed (no promotion of apt.benixos.com).

Standard library only. Set GITHUB_TOKEN to avoid the anonymous rate limit.
On any fetch failure the previous data file is kept, so a GitHub outage
never empties a page.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_data")

BLOG_REPO = "dlockamy/dlockamy.github.io"
BLOG_URL = "https://dlockamy.com/posts/{y}/{m}/{d}/{slug}/"
BLOG_SINCE = "2026-10-19"  # the series starts here
BLOG_MATCH = {"benixos", "slashbuilder", "hearth", "kits"}  # categories or tags

REPOS = [
    "benixos/book",
    "slash-builder/hearth",
    "slash-builder/kit-book",
    "slash-builder/storage-kit",
    "slash-builder/substrate-kit",
    "slash-builder/service-kit",
    "slash-builder/identity-kit",
    "slash-builder/spec-kit",
    "slash-builder/app-context-kit",
    "slash-builder/bitchain",
    "slash-builder/benix-claim-agent",
    "slash-builder/benix-mdns-advertiser",
]
CHANGES_DAYS = 90
CHANGES_MAX = 80
SKIP = re.compile(r"^(Merge (pull request|branch)|chore(\(deps\))?: bump|chore: bump version|Bump )", re.I)


def get(url, raw=False):
    req = urllib.request.Request(url, headers={"User-Agent": "benixos.com-build"})
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
        req.add_header("Accept", "application/vnd.github+json")
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8")
    return body if raw else json.loads(body)


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        k, sep, v = line.partition(":")
        if not sep or line.startswith((" ", "\t")):
            continue
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
        else:
            v = v.strip("'\"")
        out[k.strip()] = v
    return out


def as_list(v):
    if isinstance(v, list):
        return v
    return v.split() if v else []


def writing():
    listing = get(f"https://api.github.com/repos/{BLOG_REPO}/contents/_posts")
    posts = []
    for f in listing:
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})-(.+)\.(md|markdown)$", f["name"])
        if not m or f["name"][:10] < BLOG_SINCE:
            continue
        fm = front_matter(get(f["download_url"], raw=True))
        if str(fm.get("published", "true")).lower() == "false":
            continue
        labels = {x.lower() for x in as_list(fm.get("categories")) + as_list(fm.get("tags"))}
        if not labels & BLOG_MATCH:
            continue
        y, mo, d, slug = m.group(1), m.group(2), m.group(3), m.group(4)
        posts.append({
            "date": f"{y}-{mo}-{d}",
            "title": fm.get("title", slug),
            "excerpt": fm.get("excerpt", ""),
            "url": BLOG_URL.format(y=y, m=mo, d=d, slug=slug),
        })
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


def changes():
    since = (datetime.now(timezone.utc) - timedelta(days=CHANGES_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    items = []
    for repo in REPOS:
        info = get(f"https://api.github.com/repos/{repo}")
        if info.get("private") or info.get("visibility") != "public":
            print(f"skip {repo}: not public", file=sys.stderr)
            continue
        for c in get(f"https://api.github.com/repos/{repo}/commits?since={since}&per_page=50"):
            if len(c.get("parents", [])) > 1:
                continue
            msg = c["commit"]["message"].split("\n", 1)[0].strip()
            if SKIP.match(msg) or (c.get("author") or {}).get("type") == "Bot":
                continue
            pr = None
            m = re.search(r"\s*\(#(\d+)\)$", msg)
            if m:
                pr = f"https://github.com/{repo}/pull/{m.group(1)}"
                msg = msg[: m.start()]
            items.append({
                "date": c["commit"]["committer"]["date"][:10],
                "time": c["commit"]["committer"]["date"],
                "repo": repo,
                "name": repo.split("/", 1)[1],
                "message": msg,
                "sha": c["sha"][:7],
                "url": c["html_url"],
                "pr": pr,
            })
    items.sort(key=lambda i: i["time"], reverse=True)
    return items[:CHANGES_MAX]


def write(name, fn):
    path = os.path.join(DATA, name)
    try:
        data = fn()
    except Exception as e:  # keep the last good file
        print(f"warning: {name} not refreshed: {e}", file=sys.stderr)
        return
    os.makedirs(DATA, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"{name}: {len(data)} entries")


if __name__ == "__main__":
    write("writing.json", writing)
    write("changes.json", changes)
