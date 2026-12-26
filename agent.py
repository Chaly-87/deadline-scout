#!/usr/bin/env python3
"""Deadline Scout — personal agent for Fly.io Hack-mas 2026.
Runs on a Sprite. Uses a Sprites connector (GitHub) through the gateway:
the credential never enters the Sprite. Locally it falls back to the
public GitHub API so the demo is testable anywhere. No personal data:
watchlist is sample/public data only.
"""
import json, os, subprocess, urllib.request, datetime

SAMPLE = [
 {"name":"Fly.io Hack-mas 2026","deadline":"2027-01-02T08:00:00+00:00","prize":"$2,500","url":"https://fly.io/hackmas"},
 {"name":"Example Grant (sample)","deadline":"2027-01-15T23:59:00+00:00","prize":"$5,000","url":"https://example.com"},
 {"name":"Example Hackathon (sample)","deadline":"2026-12-30T23:59:00+00:00","prize":"$1,000","url":"https://example.com"},
]

def github_via_connector(repo="superfly/sprites-js"):
    """Call GitHub through the Sprites connector gateway if configured.
    Env on the Sprite: SPRITES_GATEWAY (e.g. http://sprite.internal/v1/gateway)
    and GITHUB_CONNECTION_ID. Falls back to public API for local demo."""
    gw = os.environ.get("SPRITES_GATEWAY_BASE_URL")
    if not gw:
        try:
            out = subprocess.run(["sprite-env","connectors","list"], capture_output=True, text=True, timeout=20)
            data = json.loads(out.stdout)
            for c in data.get("connections", []):
                if c.get("provider") == "github" and c.get("gateway_base_url"):
                    gw = c["gateway_base_url"]; break
        except Exception:
            gw = None
    if gw:
        url = f"{gw.rstrip('/')}/repos/{repo}"
        via = "sprites-connector"
    else:
        url = f"https://api.github.com/repos/{repo}"
        via = "public-api-fallback (local demo only)"
    req = urllib.request.Request(url, headers={"User-Agent":"deadline-scout","Accept":"application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.load(r)
    return {"repo": d.get("full_name"), "stars": d.get("stargazers_count"),
            "open_issues": d.get("open_issues_count"), "via": via}

def brief(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    items = []
    for it in SAMPLE:
        dl = datetime.datetime.fromisoformat(it["deadline"])
        days = (dl - now).days
        items.append({**it, "days_left": days, "urgency": "🔴" if days<=3 else "🟡" if days<=14 else "🟢"})
    items.sort(key=lambda x: x["days_left"])
    lines = [f"🎄 Deadline Scout brief — {now.date()} (sample/public data, demo agent)"]
    for i in items:
        lines.append(f"{i['urgency']} {i['name']} — {i['days_left']}d left · {i['prize']} · {i['url']}")
    try:
        g = github_via_connector()
        lines.append(f"Connector check: {g['repo']} ⭐{g['stars']} issues:{g['open_issues']} via {g['via']}")
    except Exception as e:
        lines.append(f"Connector check failed: {e}")
    return "\n".join(lines)

if __name__ == "__main__":
    print(brief())
