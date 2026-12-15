#!/usr/bin/env python3
"""Refresh a public-only selected-repository commit snapshot; no API credentials."""
import argparse
import datetime as dt
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/public-activity.json"
ART = ROOT / "assets/generated/commit-skyline.svg"
STATIC_ART = ROOT / "assets/generated/commit-skyline-static.svg"
STATIC_STYLE = "<style> *{animation:none!important;transition:none!important}.light,.transfer,.route{display:none!important} </style>"
SUMMARY = ROOT / "data/PUBLIC-ACTIVITY.md"
OWNER = "GlitchedPhoenix38"
REPOS = ["money-heist","FizzScribe","Text-to-Audio","animation-explained","portfolio2.0","terminal-ai-assistant","TechPicks"]
METRIC = "Returned default-branch commit entries with matching GitHub author and UTC author date, across seven selected public repositories; not GitHub contribution totals."

def get(path, **params):
    url = "https://api.github.com/repos/" + OWNER + "/" + path
    if params:
        url += "?" + urlencode(params)
    req = Request(url, headers={"Accept": "application/vnd.github+json",
        "User-Agent": "GlitchedPhoenix38-public-profile-refresh",
        "X-GitHub-Api-Version": "2022-11-28"})
    with urlopen(req, timeout=30) as response:
        return json.load(response)

def fetch(today):
    start = today - dt.timedelta(days=30)
    end = today - dt.timedelta(days=1)
    days = {(start + dt.timedelta(days=i)).isoformat(): 0 for i in range(30)}
    repos = {}
    metadata = {}
    for name in REPOS:
        meta = get(name)
        if meta.get("private") is not False or meta.get("visibility") != "public":
            raise RuntimeError("Expected public repository: " + name)
        metadata[name] = {"language": meta.get("language"), "stars": meta["stargazers_count"], "forks": meta["forks_count"]}
        counts, seen = {}, set()
        for page in range(1, 11):
            items = get(name + "/commits", author=OWNER, sha=meta["default_branch"],
                        since=start.isoformat()+"T00:00:00Z",
                        until=end.isoformat()+"T23:59:59Z", per_page=100, page=page)
            if not isinstance(items, list):
                raise ValueError("Unexpected response")
            for item in items:
                sha = item["sha"]
                if sha in seen:
                    continue
                seen.add(sha)
                if (item.get("author") or {}).get("login", "").lower() != OWNER.lower():
                    continue
                date = dt.datetime.fromisoformat(item["commit"]["author"]["date"].replace("Z", "+00:00")).astimezone(dt.timezone.utc).date().isoformat()
                if date in days:
                    counts[date] = counts.get(date, 0) + 1
                    days[date] += 1
            if len(items) < 100:
                break
        else:
            raise RuntimeError("Page limit exceeded; preserve last known good data")
        repos[name] = counts
    return {"owner": OWNER, "from": start.isoformat(), "to": end.isoformat(),
            "metric": METRIC, "repositories": repos, "days": days,
            "metadata_as_of": today.isoformat(), "metadata": metadata}

def validate(s):
    start = dt.date.fromisoformat(s["from"])
    end = dt.date.fromisoformat(s["to"])
    assert (end - start).days == 29
    expected = [(start + dt.timedelta(days=i)).isoformat() for i in range(30)]
    assert list(s["days"]) == expected
    assert set(s["repositories"]) == set(REPOS)
    assert set(s["metadata"]) == set(REPOS)
    dt.date.fromisoformat(s["metadata_as_of"])
    for m in s["metadata"].values():
        assert m["language"] is None or isinstance(m["language"], str)
        assert all(type(m[k]) is int and m[k] >= 0 for k in ("stars", "forks"))
    for values in s["repositories"].values():
        assert all(d in s["days"] and type(n) is int and n >= 0 for d,n in values.items())
    for d,n in s["days"].items():
        assert type(n) is int and n >= 0
        assert n == sum(values.get(d,0) for values in s["repositories"].values())

def render(s):
    validate(s)
    total = sum(s["days"].values())
    active = sum(n>0 for n in s["days"].values())
    maximum = max(1, *s["days"].values())
    bars = []
    for i,(d,n) in enumerate(s["days"].items()):
        x = 27+i*16.7
        h = int(n/maximum*105+0.5) if n else 3
        y = 192-h
        color = "#86ad85" if n else "#405b4c"
        bars.append(f'<g><title>{d}: {n} commit entries</title><rect x="{x:.1f}" y="{y}" width="11" height="{h}" fill="{color}"/>')
        if n:
            bars.append(f'<path d="M{x:.1f} {y}l4 -4h11l-4 4Z" fill="#d5bf91"/><text x="{x+5.5:.1f}" y="{y-8}" font-size="16" fill="#e9e1cd" text-anchor="middle">{n}</text>')
        bars.append("</g>")
    style = ".light{animation:cross 12s cubic-bezier(.4,0,.2,1) infinite}@keyframes cross{0%,12%{transform:translateX(0);opacity:0}20%{opacity:.7}72%{transform:translateX(487px);opacity:.7}82%,100%{transform:translateX(487px);opacity:0}}@media (prefers-reduced-motion: reduce){*{animation:none!important}.light{display:none}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="560" height="256" viewBox="0 0 560 256" role="img" aria-labelledby="title desc"><title id="title">Commit skyline, {s["from"]} to {s["to"]}</title><desc id="desc">{total} matching commit entries across {active} active days in seven selected public repositories, not account-wide contributions.</desc><style>{style}</style><rect width="560" height="256" fill="#132923"/><text x="24" y="35" fill="#f0e9d7" font-family="Georgia,serif" font-size="29">A month in the open</text><text x="25" y="60" fill="#b8c8b7" font-family="Arial,sans-serif" font-size="17">{total} commits · {active} active days · 7 public repos</text><g font-family="Arial,sans-serif">{"".join(bars)}</g><path d="M25 193H535" stroke="#81927d"/><path class="light" d="M28 77V192" stroke="#e2c58e" stroke-width="1.5" opacity="0"/><g font-family="Arial,sans-serif" fill="#b8c8b7" font-size="14"><text x="25" y="218">{s["from"]}</text><text x="535" y="218" text-anchor="end">{s["to"]}</text><text x="25" y="241">UTC author dates · selected default branches</text></g></svg>\n')

def summary(s):
    lines = ["# Selected public commit activity", "", f"UTC dates: {s['from']} to {s['to']}.",
             "", METRIC, "", "| Repository | Commit entries |", "| --- | ---: |"]
    lines += [f"| {name} | {sum(s['repositories'][name].values())} |" for name in REPOS]
    lines += ["", f"Public metadata snapshot: {s['metadata_as_of']} (UTC). Primary language is GitHub repository metadata, not skill level or language bytes.", "", "| Repository | Primary language | Stars | Forks |", "| --- | --- | ---: | ---: |"]
    for name in REPOS:
        m = s["metadata"][name]
        language = (m["language"] or "Not set").replace("|", "\\|")
        lines.append(f"| {name} | {language} | {m['stars']} | {m['forks']} |")
    lines += ["", "| UTC date | Commit entries |", "| --- | ---: |"]
    lines += [f"| {d} | {n} |" for d,n in s["days"].items()]
    return "\n".join(lines)+"\n"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="Regenerate from checked-in snapshot")
    args = parser.parse_args()
    s = json.loads(DATA.read_text()) if args.offline else fetch(dt.datetime.now(dt.timezone.utc).date())
    validate(s)
    art = render(s)
    ET.fromstring(art)
    static_art = art.replace("</svg>", STATIC_STYLE + "</svg>")
    ET.fromstring(static_art)
    files = {DATA: json.dumps(s, indent=2)+"\n", ART: art, STATIC_ART: static_art, SUMMARY: summary(s)}
    # Fetch/validate all data before touching files. A failure aborts the workflow before push.
    for path,content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_text() != content:
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(content, encoding="utf-8")
            tmp.replace(path)

if __name__ == "__main__":
    main()
