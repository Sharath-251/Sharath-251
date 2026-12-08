#!/usr/bin/env python3
"""Generate Midnight Nexus dark-themed SVG analytics cards from cached GitHub stats."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = ROOT / "assets" / "generated" / "github_stats.json"
OUT_DIR = ROOT / "assets" / "generated"


def generate_stats_card(stats: dict) -> str:
    username = html.escape(stats.get("username", "Sharath-251"))
    repos = stats.get("public_repos", 0)
    stars = stats.get("total_stars", 0)
    forks = stats.get("total_forks", 0)
    followers = stats.get("followers", 0)
    fetched = html.escape(stats.get("fetched_at", "")[:10] or "N/A")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 190" width="540" height="190">
  <rect width="540" height="190" rx="12" fill="#090711" stroke="#A78BFA" stroke-opacity="0.35" stroke-width="1.5" />
  <rect x="0" y="0" width="540" height="36" rx="12" fill="#151020" />
  <circle cx="20" cy="18" r="5" fill="#FB5252" />
  <circle cx="38" cy="18" r="5" fill="#FACC15" />
  <circle cx="56" cy="18" r="5" fill="#4ADE80" />
  <text x="270" y="22" text-anchor="middle" fill="#A78BFA" font-family="ui-monospace, monospace" font-size="12" font-weight="600">
    MIDNIGHT NEXUS // GITHUB TELEMETRY ({username})
  </text>

  <g font-family="system-ui, -apple-system, sans-serif">
    <rect x="24" y="54" width="112" height="86" rx="8" fill="#191329" stroke="#38BDF8" stroke-opacity="0.3" />
    <text x="80" y="90" text-anchor="middle" fill="#38BDF8" font-size="24" font-weight="700">{repos}</text>
    <text x="80" y="118" text-anchor="middle" fill="#94A3B8" font-size="11">PUBLIC REPOS</text>

    <rect x="150" y="54" width="112" height="86" rx="8" fill="#191329" stroke="#FACC15" stroke-opacity="0.3" />
    <text x="206" y="90" text-anchor="middle" fill="#FACC15" font-size="24" font-weight="700">{stars}</text>
    <text x="206" y="118" text-anchor="middle" fill="#94A3B8" font-size="11">TOTAL STARS</text>

    <rect x="276" y="54" width="112" height="86" rx="8" fill="#191329" stroke="#A78BFA" stroke-opacity="0.3" />
    <text x="332" y="90" text-anchor="middle" fill="#A78BFA" font-size="24" font-weight="700">{forks}</text>
    <text x="332" y="118" text-anchor="middle" fill="#94A3B8" font-size="11">TOTAL FORKS</text>

    <rect x="402" y="54" width="114" height="86" rx="8" fill="#191329" stroke="#4ADE80" stroke-opacity="0.3" />
    <text x="459" y="90" text-anchor="middle" fill="#4ADE80" font-size="24" font-weight="700">{followers}</text>
    <text x="459" y="118" text-anchor="middle" fill="#94A3B8" font-size="11">FOLLOWERS</text>
  </g>

  <text x="270" y="170" text-anchor="middle" fill="#64748B" font-family="ui-monospace, monospace" font-size="10">
    Synced via GitHub API • Last updated: {fetched}
  </text>
</svg>
"""


def generate_languages_card(stats: dict) -> str:
    langs = list(stats.get("languages", {}).items())[:5]
    total = sum(count for _, count in langs) or 1
    palette = ["#A78BFA", "#38BDF8", "#4ADE80", "#FACC15", "#FB5252"]

    rows = []
    y = 62
    for idx, (lang, count) in enumerate(langs):
        pct = round((count / total) * 100, 1)
        bar_w = max(8, int((count / total) * 320))
        color = palette[idx % len(palette)]
        rows.append(
            f'<text x="24" y="{y}" fill="#E2E8F0" font-family="ui-monospace, monospace" font-size="12">{html.escape(lang)}</text>'
            f'<rect x="140" y="{y - 10}" width="320" height="10" rx="5" fill="#191329" />'
            f'<rect x="140" y="{y - 10}" width="{bar_w}" height="10" rx="5" fill="{color}" />'
            f'<text x="516" y="{y}" text-anchor="end" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="11">{pct}%</text>'
        )
        y += 24

    if not rows:
        rows.append(
            '<text x="270" y="110" text-anchor="middle" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12">'
            "No public language data available yet.</text>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 190" width="540" height="190">
  <rect width="540" height="190" rx="12" fill="#090711" stroke="#38BDF8" stroke-opacity="0.35" stroke-width="1.5" />
  <rect x="0" y="0" width="540" height="36" rx="12" fill="#151020" />
  <text x="270" y="22" text-anchor="middle" fill="#38BDF8" font-family="ui-monospace, monospace" font-size="12" font-weight="600">
    LANGUAGE DISTRIBUTION // PUBLIC REPOSITORIES
  </text>
  {"".join(rows)}
</svg>
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    (OUT_DIR / "stats-card.svg").write_text(generate_stats_card(stats), encoding="utf-8")
    (OUT_DIR / "languages-card.svg").write_text(generate_languages_card(stats), encoding="utf-8")
    print("[OK] Generated stats-card.svg and languages-card.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
