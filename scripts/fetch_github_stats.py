#!/usr/bin/env python3
"""Fetch real public GitHub statistics for the configured user and cache to JSON."""

import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "profile.config.json"
OUT_PATH = ROOT / "assets" / "generated" / "github_stats.json"


def api_get(url: str, token: str | None = None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "midnight-nexus-profile-bot",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    username = config["profile"]["username"]
    token = os.environ.get("GITHUB_TOKEN") or None

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    try:
        user_data = api_get(f"https://api.github.com/users/{username}", token)
        repos = api_get(
            f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated",
            token,
        )
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"[WARN] GitHub API request failed: {exc}")
        if OUT_PATH.exists():
            print("[INFO] Keeping existing cached github_stats.json")
            return 0
        fallback = {
            "username": username,
            "fetched_at": datetime.now(timezone.utc).isoformat(),
            "status": "unavailable",
            "public_repos": 0,
            "followers": 0,
            "following": 0,
            "total_stars": 0,
            "total_forks": 0,
            "languages": {},
            "recent_repos": [],
        }
        OUT_PATH.write_text(json.dumps(fallback, indent=2), encoding="utf-8")
        return 0

    total_stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
    total_forks = sum(r.get("forks_count", 0) for r in repos if not r.get("fork"))

    lang_counts: dict[str, int] = {}
    for r in repos:
        if r.get("fork"):
            continue
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1

    recent_repos = [
        {
            "name": r.get("name"),
            "description": r.get("description") or "",
            "html_url": r.get("html_url"),
            "language": r.get("language") or "N/A",
            "stars": r.get("stargazers_count", 0),
            "updated_at": r.get("updated_at"),
        }
        for r in repos[:5]
        if not r.get("fork")
    ]

    payload = {
        "username": username,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "status": "ok",
        "public_repos": user_data.get("public_repos", 0),
        "followers": user_data.get("followers", 0),
        "following": user_data.get("following", 0),
        "created_at": user_data.get("created_at", ""),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "languages": dict(sorted(lang_counts.items(), key=lambda x: x[1], reverse=True)),
        "recent_repos": recent_repos,
    }

    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[OK] Cached GitHub stats for {username} -> {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
