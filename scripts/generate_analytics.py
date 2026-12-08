#!/usr/bin/env python3
"""Generate animated Midnight Nexus SVG analytics cards and live contribution snake."""

import html
import json
import random
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS_PATH = ROOT / "assets" / "generated" / "github_stats.json"
OUT_DIR = ROOT / "assets" / "generated"


def generate_stats_card(stats: dict) -> str:
    username = html.escape(stats.get("username", "Sharath-251"))
    repos = stats.get("public_repos", 0)
    contributions = stats.get("total_contributions", 0)
    streak = stats.get("current_streak", 0)
    followers = stats.get("followers", 0)
    fetched = html.escape(stats.get("fetched_at", "")[:16].replace("T", " ") or "N/A")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 205" width="100%">
  <defs>
    <linearGradient id="stSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090711" stop-opacity="0" />
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="1" />
      <stop offset="100%" stop-color="#090711" stop-opacity="0" />
    </linearGradient>
  </defs>
  <rect width="540" height="205" rx="12" fill="#090711" stroke="#A78BFA" stroke-opacity="0.45" stroke-width="1.5" />
  <rect x="0" y="0" width="540" height="36" rx="12" fill="#151020" />
  <circle cx="20" cy="18" r="5" fill="#FB5252" />
  <circle cx="38" cy="18" r="5" fill="#FACC15" />
  <circle cx="56" cy="18" r="5" fill="#4ADE80">
    <animate attributeName="r" values="4;6;4" dur="1.6s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="1;0.4;1" dur="1.6s" repeatCount="indefinite" />
  </circle>
  <text x="270" y="22" text-anchor="middle" fill="#A78BFA" font-family="ui-monospace, monospace" font-size="12" font-weight="700">
    MIDNIGHT NEXUS // TELEMETRY ({username})
  </text>

  <!-- Sweeping neon scan beam -->
  <rect x="-160" y="35" width="160" height="2" fill="url(#stSweep)">
    <animate attributeName="x" values="-160;540" dur="3.2s" repeatCount="indefinite" />
  </rect>

  <g font-family="system-ui, -apple-system, sans-serif">
    <rect x="20" y="52" width="116" height="92" rx="10" fill="#191329" stroke="#38BDF8" stroke-width="1.4" stroke-opacity="0.5">
      <animate attributeName="stroke-opacity" values="0.3;0.95;0.3" dur="3s" begin="0s" repeatCount="indefinite" />
    </rect>
    <text x="78" y="92" text-anchor="middle" fill="#38BDF8" font-size="25" font-weight="800">{repos}</text>
    <text x="78" y="122" text-anchor="middle" fill="#94A3B8" font-size="10.5" font-weight="600">PUBLIC REPOS</text>

    <rect x="148" y="52" width="116" height="92" rx="10" fill="#191329" stroke="#A78BFA" stroke-width="1.4" stroke-opacity="0.5">
      <animate attributeName="stroke-opacity" values="0.3;0.95;0.3" dur="3s" begin="0.7s" repeatCount="indefinite" />
    </rect>
    <text x="206" y="92" text-anchor="middle" fill="#A78BFA" font-size="25" font-weight="800">{contributions}</text>
    <text x="206" y="122" text-anchor="middle" fill="#94A3B8" font-size="10.5" font-weight="600">CONTRIBUTIONS</text>

    <rect x="276" y="52" width="116" height="92" rx="10" fill="#191329" stroke="#FACC15" stroke-width="1.4" stroke-opacity="0.5">
      <animate attributeName="stroke-opacity" values="0.3;0.95;0.3" dur="3s" begin="1.4s" repeatCount="indefinite" />
    </rect>
    <text x="334" y="92" text-anchor="middle" fill="#FACC15" font-size="25" font-weight="800">{streak}d</text>
    <text x="334" y="122" text-anchor="middle" fill="#94A3B8" font-size="10.5" font-weight="600">ACTIVE STREAK</text>

    <rect x="404" y="52" width="116" height="92" rx="10" fill="#191329" stroke="#4ADE80" stroke-width="1.4" stroke-opacity="0.5">
      <animate attributeName="stroke-opacity" values="0.3;0.95;0.3" dur="3s" begin="2.1s" repeatCount="indefinite" />
    </rect>
    <text x="462" y="92" text-anchor="middle" fill="#4ADE80" font-size="25" font-weight="800">{followers}</text>
    <text x="462" y="122" text-anchor="middle" fill="#94A3B8" font-size="10.5" font-weight="600">FOLLOWERS</text>
  </g>

  <circle cx="152" cy="176" r="3.5" fill="#4ADE80">
    <animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite" />
  </circle>
  <text x="278" y="180" text-anchor="middle" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="10.5">
    LIVE SYNC (UTC): {fetched}
  </text>
</svg>
"""


def generate_languages_card(stats: dict) -> str:
    langs = list(stats.get("languages", {}).items())[:5]
    total = sum(count for _, count in langs) or 1
    palette = ["#A78BFA", "#38BDF8", "#4ADE80", "#FACC15", "#FB5252"]

    rows = []
    y = 66
    for idx, (lang, count) in enumerate(langs):
        pct = round((count / total) * 100, 1)
        bar_w = max(16, int((count / total) * 265))
        color = palette[idx % len(palette)]
        delay = f"{idx * 0.25}s"
        label = html.escape(lang if len(lang) <= 18 else lang[:16] + "..")
        rows.append(
            f'<circle cx="26" cy="{y - 4}" r="4" fill="{color}">'
            f'<animate attributeName="r" values="3;5;3" dur="2s" begin="{delay}" repeatCount="indefinite" />'
            f"</circle>"
            f'<text x="38" y="{y}" fill="#F8FAFC" font-family="ui-monospace, monospace" font-size="12" font-weight="600">{label}</text>'
            f'<rect x="188" y="{y - 10}" width="265" height="10" rx="5" fill="#191329" />'
            f'<rect x="188" y="{y - 10}" width="{bar_w}" height="10" rx="5" fill="{color}">'
            f'<animate attributeName="width" values="12;{bar_w};{bar_w}" keyTimes="0;0.25;1" dur="5s" begin="{delay}" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0.75;1;0.75" dur="2.5s" begin="{delay}" repeatCount="indefinite" />'
            f"</rect>"
            f'<text x="518" y="{y}" text-anchor="end" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="11">{pct}%</text>'
        )
        y += 26

    if not rows:
        rows.append(
            '<text x="270" y="115" text-anchor="middle" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12">'
            "Syncing public repository languages...</text>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 205" width="100%">
  <defs>
    <linearGradient id="lgSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090711" stop-opacity="0" />
      <stop offset="50%" stop-color="#A78BFA" stop-opacity="1" />
      <stop offset="100%" stop-color="#090711" stop-opacity="0" />
    </linearGradient>
  </defs>
  <rect width="540" height="205" rx="12" fill="#090711" stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.5" />
  <rect x="0" y="0" width="540" height="36" rx="12" fill="#151020" />
  <text x="270" y="22" text-anchor="middle" fill="#38BDF8" font-family="ui-monospace, monospace" font-size="12" font-weight="700">
    LANGUAGE MATRIX // PUBLIC REPOSITORIES
  </text>
  <rect x="-160" y="35" width="160" height="2" fill="url(#lgSweep)">
    <animate attributeName="x" values="540;-160" dur="3.4s" repeatCount="indefinite" />
  </rect>
  {"".join(rows)}
</svg>
"""


def generate_contribution_snake(stats: dict) -> str:
    username = html.escape(stats.get("username", "Sharath-251"))
    total = stats.get("total_contributions", 0)
    streak = stats.get("current_streak", 0)
    longest = stats.get("longest_streak", 0)
    days = stats.get("contribution_days", [])

    # Build 53 columns x 7 rows (Sun=0..Sat=6)
    cols = 53
    rows = 7
    grid = [[0 for _ in range(rows)] for _ in range(cols)]

    if days:
        parsed = []
        for d in days:
            try:
                dt = date.fromisoformat(d["date"])
                parsed.append((dt, int(d.get("level", 0))))
            except Exception:
                continue
        parsed.sort(key=lambda x: x[0])
        if parsed:
            end_dt = parsed[-1][0]
            # Find Sunday of the week 52 weeks before end_dt's week
            end_sun_offset = (end_dt.weekday() + 1) % 7
            end_week_sun = date.fromordinal(end_dt.toordinal() - end_sun_offset)
            start_sun = date.fromordinal(end_week_sun.toordinal() - (cols - 1) * 7)
            for dt, lvl in parsed:
                delta = (dt - start_sun).days
                if 0 <= delta < cols * 7:
                    c = delta // 7
                    r = delta % 7
                    grid[c][r] = max(0, min(4, lvl))

    level_colors = {
        0: "#151020",
        1: "#38BDF8",
        2: "#A78BFA",
        3: "#FB5252",
        4: "#4ADE80",
    }

    # Layout inside 1100 x 260
    start_x = 72
    start_y = 66
    step = 18
    cell = 14

    # 120+ randomized snake animation variants (8 traversal modes x random offsets x directions x palettes)
    def build_random_cycle(mode: int) -> list[tuple[int, int]]:
        pts: list[tuple[int, int]] = []
        col_offset = random.randint(0, cols - 1)
        row_offset = random.randint(0, rows - 1)
        col_seq = [(c + col_offset) % cols for c in range(cols)]
        row_seq = [(r + row_offset) % rows for r in range(rows)]
        if random.random() < 0.5:
            col_seq.reverse()
        if random.random() < 0.5:
            row_seq.reverse()

        m = mode % 8
        if m == 0:
            for c in col_seq:
                r_list = list(row_seq)
                if random.random() < 0.5:
                    r_list.reverse()
                for r in r_list:
                    pts.append((c, r))
        elif m == 1:
            for r in row_seq:
                c_list = list(col_seq)
                if random.random() < 0.5:
                    c_list.reverse()
                for c in c_list:
                    pts.append((c, r))
        elif m == 2:
            for step_i in range(cols + rows - 1):
                diag = [(c, step_i - c) for c in col_seq if 0 <= step_i - c < rows]
                if random.random() < 0.5:
                    diag.reverse()
                pts.extend(diag)
        elif m == 3:
            for step_i in range(-(rows - 1), cols):
                diag = [(c, c - step_i) for c in col_seq if 0 <= c - step_i < rows]
                if random.random() < 0.5:
                    diag.reverse()
                pts.extend(diag)
        elif m == 4:
            # Quadrant block sweep
            mid_c = cols // 2
            quads = [col_seq[:mid_c], col_seq[mid_c:]]
            if random.random() < 0.5:
                quads.reverse()
            for q in quads:
                for c in q:
                    r_list = list(row_seq)
                    if random.random() < 0.5:
                        r_list.reverse()
                    for r in r_list:
                        pts.append((c, r))
        elif m == 5:
            # Interleaved even/odd columns
            even_cols = [c for i, c in enumerate(col_seq) if i % 2 == 0]
            odd_cols = [c for i, c in enumerate(col_seq) if i % 2 == 1]
            for c in even_cols + odd_cols:
                for r in (row_seq if c % 2 == 0 else list(reversed(row_seq))):
                    pts.append((c, r))
        elif m == 6:
            # Interleaved even/odd rows
            even_rows = [r for i, r in enumerate(row_seq) if i % 2 == 0]
            odd_rows = [r for i, r in enumerate(row_seq) if i % 2 == 1]
            for r in even_rows + odd_rows:
                for c in (col_seq if r % 2 == 0 else list(reversed(col_seq))):
                    pts.append((c, r))
        else:
            # Perimeter-inward / spiral-like sweep
            top, bottom, left, right = 0, rows - 1, 0, cols - 1
            while top <= bottom and left <= right:
                for c in range(left, right + 1):
                    pts.append((c, top))
                top += 1
                for r in range(top, bottom + 1):
                    pts.append((right, r))
                right -= 1
                if top <= bottom:
                    for c in range(right, left - 1, -1):
                        pts.append((c, bottom))
                    bottom -= 1
                if left <= right:
                    for r in range(bottom, top - 1, -1):
                        pts.append((left, r))
                    left += 1
            if random.random() < 0.5:
                pts.reverse()
        return pts

    modes = random.sample(range(8), 4)
    path_coords: list[tuple[int, int]] = []
    for m in modes:
        path_coords.extend(build_random_cycle(m))

    hit_step: dict[tuple[int, int], int] = {}
    for idx, coord in enumerate(path_coords):
        if coord not in hit_step:
            hit_step[coord] = idx

    n_steps = len(path_coords)
    dur_sec = random.randint(44, 60)
    key_times = ";".join(f"{i / (n_steps - 1):.4f}" for i in range(n_steps))

    # Build grid cell rects
    cell_rects = []
    for c in range(cols):
        for r in range(rows):
            lvl = grid[c][r]
            x = start_x + c * step
            y = start_y + r * step
            color = level_colors[lvl]
            if lvl > 0:
                idx = hit_step[(c, r)]
                t_hit = idx / (n_steps - 1)
                t0 = max(0.001, round(t_hit - 0.004, 4))
                t1 = max(t0 + 0.001, round(t_hit, 4))
                t2 = min(0.996, max(t1 + 0.002, round(t_hit + 0.012, 4)))
                t3 = min(0.998, max(t2 + 0.002, round(t_hit + 0.035, 4)))
                if t0 < t1 < t2 < t3 < 1.0:
                    cell_rects.append(
                        f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}">'
                        f'<animate attributeName="fill" values="{color};{color};#FFFFFF;#4ADE80;#100B1D;{color}" '
                        f'keyTimes="0;{t0:.4f};{t1:.4f};{t2:.4f};{t3:.4f};1" dur="{dur_sec}s" repeatCount="indefinite" />'
                        f"</rect>"
                    )
                    continue
            cell_rects.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{color}" />'
            )

    # Build 7-segment glowing snake
    snake_segments = [
        ("#A78BFA", 14, 1.0, 3),
        ("#9F7AEA", 13, 0.92, 3),
        ("#38BDF8", 12, 0.85, 3),
        ("#38BDF8", 11, 0.72, 3),
        ("#4ADE80", 10, 0.60, 2.5),
        ("#4ADE80", 9, 0.48, 2.5),
        ("#38BDF8", 8, 0.35, 2),
    ]
    snake_svg = []
    for seg_idx, (seg_color, size, opacity, rx) in enumerate(snake_segments):
        pad = (cell - size) / 2
        xs = []
        ys = []
        for step_idx in range(n_steps):
            c, r = path_coords[max(0, step_idx - seg_idx)]
            xs.append(f"{start_x + c * step + pad:.1f}")
            ys.append(f"{start_y + r * step + pad:.1f}")
        x_vals = ";".join(xs)
        y_vals = ";".join(ys)
        snake_svg.append(
            f'<rect x="{xs[0]}" y="{ys[0]}" width="{size}" height="{size}" rx="{rx}" fill="{seg_color}" fill-opacity="{opacity}">'
            f'<animate attributeName="x" values="{x_vals}" keyTimes="{key_times}" calcMode="linear" dur="{dur_sec}s" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{y_vals}" keyTimes="{key_times}" calcMode="linear" dur="{dur_sec}s" repeatCount="indefinite" />'
            f"</rect>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 250" width="100%">
  <defs>
    <linearGradient id="snkSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090711" stop-opacity="0" />
      <stop offset="50%" stop-color="#A78BFA" stop-opacity="1" />
      <stop offset="100%" stop-color="#090711" stop-opacity="0" />
    </linearGradient>
  </defs>

  <rect width="1100" height="250" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.45" stroke-width="1.5" />
  <rect x="0" y="0" width="1100" height="38" rx="14" fill="#151020" />
  <circle cx="22" cy="19" r="5" fill="#FB5252" />
  <circle cx="40" cy="19" r="5" fill="#FACC15" />
  <circle cx="58" cy="19" r="5" fill="#4ADE80">
    <animate attributeName="r" values="4;6;4" dur="1.5s" repeatCount="indefinite" />
  </circle>
  <text x="550" y="23" text-anchor="middle" fill="#A78BFA" font-family="ui-monospace, monospace" font-size="12" font-weight="700" letter-spacing="1">
    MIDNIGHT NEXUS // LIVE CONTRIBUTION SNAKE ({username})
  </text>
  <rect x="-260" y="37" width="260" height="2" fill="url(#snkSweep)">
    <animate attributeName="x" values="-260;1100" dur="4s" repeatCount="indefinite" />
  </rect>

  <!-- Weekday Labels -->
  <g fill="#64748B" font-family="ui-monospace, monospace" font-size="10">
    <text x="36" y="95">Mon</text>
    <text x="36" y="131">Wed</text>
    <text x="36" y="167">Fri</text>
  </g>

  <!-- Live Contribution Calendar Grid -->
  {"".join(cell_rects)}

  <!-- Animated Midnight Nexus Snake -->
  {"".join(reversed(snake_svg))}

  <!-- Bottom Live Legend & Metrics Bar -->
  <circle cx="78" cy="222" r="4" fill="#4ADE80">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.4s" repeatCount="indefinite" />
  </circle>
  <text x="90" y="226" fill="#CBD5E1" font-family="ui-monospace, monospace" font-size="11.5">
    LIVE CONTRIBUTIONS: <tspan fill="#4ADE80" font-weight="700">{total}</tspan>   •   CURRENT STREAK: <tspan fill="#FACC15" font-weight="700">{streak}d</tspan>   •   LONGEST: <tspan fill="#38BDF8" font-weight="700">{longest}d</tspan>
  </text>

  <g font-family="ui-monospace, monospace" font-size="10" fill="#94A3B8">
    <text x="890" y="225">Less</text>
    <rect x="922" y="216" width="11" height="11" rx="2.5" fill="#151020" stroke="#334155" stroke-width="0.5" />
    <rect x="938" y="216" width="11" height="11" rx="2.5" fill="#38BDF8" />
    <rect x="954" y="216" width="11" height="11" rx="2.5" fill="#A78BFA" />
    <rect x="970" y="216" width="11" height="11" rx="2.5" fill="#FB5252" />
    <rect x="986" y="216" width="11" height="11" rx="2.5" fill="#4ADE80" />
    <text x="1004" y="225">More</text>
  </g>
</svg>
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stats = json.loads(STATS_PATH.read_text(encoding="utf-8"))
    (OUT_DIR / "stats-card.svg").write_text(generate_stats_card(stats), encoding="utf-8")
    (OUT_DIR / "languages-card.svg").write_text(generate_languages_card(stats), encoding="utf-8")
    (OUT_DIR / "contribution-snake.svg").write_text(generate_contribution_snake(stats), encoding="utf-8")
    print("[OK] Generated stats-card.svg, languages-card.svg, and contribution-snake.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
