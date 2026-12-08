#!/usr/bin/env python3
"""Fetch real public GitHub stats and live contribution calendar for the configured user."""

import json
import os
import re
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone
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


def fetch_contributions_graphql(username: str, token: str) -> dict | None:
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                weekday
              }
            }
          }
        }
      }
    }
    """
    body = json.dumps({"query": query, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "midnight-nexus-profile-bot",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        days = []
        for week in cal["weeks"]:
            for d in week["contributionDays"]:
                cnt = d["contributionCount"]
                level = 0 if cnt == 0 else (1 if cnt <= 2 else (2 if cnt <= 5 else (3 if cnt <= 9 else 4)))
                days.append({"date": d["date"], "count": cnt, "level": level})
        return {"total": cal["totalContributions"], "days": days}
    except Exception as exc:
        print(f"[WARN] GraphQL contributions fetch failed: {exc}")
        return None


def fetch_contributions_html(username: str) -> dict | None:
    url = f"https://github.com/users/{username}/contributions"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; midnight-nexus-bot/1.0)"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            html_text = resp.read().decode("utf-8")
    except Exception as exc:
        print(f"[WARN] HTML contributions fetch failed: {exc}")
        return None

    m = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html_text)
    total = int(m.group(1).replace(",", "")) if m else 0
    matches = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html_text)
    if not matches:
        return None

    sorted_days = sorted(matches, key=lambda x: x[0])
    days = [{"date": d, "count": int(lvl), "level": int(lvl)} for d, lvl in sorted_days]
    if total == 0:
        total = sum(d["level"] for d in days)
    return {"total": total, "days": days}


def compute_streaks(days: list[dict]) -> tuple[int, int]:
    if not days:
        return 0, 0
    longest = 0
    running = 0
    for d in days:
        if d["level"] > 0:
            running += 1
            if running > longest:
                longest = running
        else:
            running = 0

    # Current streak: count backwards from today (allow today=0 if yesterday>0)
    by_date = {d["date"]: d["level"] for d in days}
    today = datetime.now(timezone.utc).date()
    cur = 0
    check = today
    if by_date.get(check.isoformat(), 0) == 0:
        check = today - timedelta(days=1)
    while by_date.get(check.isoformat(), 0) > 0:
        cur += 1
        check -= timedelta(days=1)
    return cur, longest


def main() -> int:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    username = config["profile"]["username"]
    token = os.environ.get("GITHUB_TOKEN") or None

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    existing = json.loads(OUT_PATH.read_text(encoding="utf-8")) if OUT_PATH.exists() else {}

    user_data = None
    repos = None
    try:
        user_data = api_get(f"https://api.github.com/users/{username}", token)
        repos = api_get(
            f"https://api.github.com/users/{username}/repos?per_page=100&sort=updated",
            token,
        )
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"[WARN] GitHub REST API failed: {exc}")

    contrib = None
    if token:
        contrib = fetch_contributions_graphql(username, token)
    if not contrib:
        contrib = fetch_contributions_html(username)

    if user_data and repos is not None:
        total_stars = sum(r.get("stargazers_count", 0) for r in repos if not r.get("fork"))
        total_forks = sum(r.get("forks_count", 0) for r in repos if not r.get("fork"))
        lang_counts: dict[str, int] = {}
        for r in repos:
            if r.get("fork"):
                continue
            lang = r.get("language")
            if lang:
                lang_counts[lang] = lang_counts.get(lang, 0) + 1
        languages = dict(sorted(lang_counts.items(), key=lambda x: x[1], reverse=True))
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
        public_repos = user_data.get("public_repos", 0)
        followers = user_data.get("followers", 0)
        following = user_data.get("following", 0)
        created_at = user_data.get("created_at", "")
    else:
        total_stars = existing.get("total_stars", 0)
        total_forks = existing.get("total_forks", 0)
        languages = existing.get("languages", {})
        recent_repos = existing.get("recent_repos", [])
        public_repos = existing.get("public_repos", 0)
        followers = existing.get("followers", 0)
        following = existing.get("following", 0)
        created_at = existing.get("created_at", "")

    days = contrib["days"] if contrib else existing.get("contribution_days", [])
    total_contributions = contrib["total"] if contrib else existing.get("total_contributions", 0)
    current_streak, longest_streak = compute_streaks(days)

    payload = {
        "username": username,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "status": "ok" if (user_data or contrib) else "cached",
        "public_repos": public_repos,
        "followers": followers,
        "following": following,
        "created_at": created_at,
        "total_stars": total_stars,
        "total_forks": total_forks,
        "total_contributions": total_contributions,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "languages": languages,
        "recent_repos": recent_repos,
        "contribution_days": days,
    }

    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(
        f"[OK] Stats updated for {username}: repos={public_repos}, "
        f"contributions={total_contributions}, streak={current_streak}d, days={len(days)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
