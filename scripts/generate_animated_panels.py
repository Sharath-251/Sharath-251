#!/usr/bin/env python3
"""Generate animated Midnight Nexus SVG panels for About, Status, Interests, and Projects."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "profile.config.json"
OUT_DIR = ROOT / "assets" / "animated"


def make_about_panel(cfg: dict) -> str:
    p = cfg["profile"]
    loc = html.escape(p["location"])
    goal = html.escape(p["career_goals"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 220" width="100%" height="220">
  <defs>
    <linearGradient id="abBorder" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#A78BFA" stop-opacity="0.2" />
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#A78BFA" stop-opacity="0.2" />
    </linearGradient>
  </defs>
  <rect width="1100" height="220" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.35" stroke-width="1.5" />
  <rect x="0" y="0" width="1100" height="36" rx="14" fill="#151020" />
  <circle cx="22" cy="18" r="5" fill="#FB5252" />
  <circle cx="40" cy="18" r="5" fill="#FACC15" />
  <circle cx="58" cy="18" r="5" fill="#4ADE80">
    <animate attributeName="opacity" values="1;0.4;1" dur="2s" repeatCount="indefinite" />
  </circle>
  <text x="550" y="22" text-anchor="middle" fill="#A78BFA" font-family="ui-monospace, monospace" font-size="12" font-weight="600">
    nexus@mysore:~$ cat ./profile.md
  </text>
  <rect x="0" y="35" width="1100" height="2" fill="url(#abBorder)">
    <animate attributeName="opacity" values="0.3;1;0.3" dur="3.5s" repeatCount="indefinite" />
  </rect>

  <text x="32" y="72" fill="#F8FAFC" font-family="system-ui, -apple-system, sans-serif" font-size="15">
    Computer Science Engineering student at <tspan fill="#A78BFA" font-weight="600">Maharaja Institute of Technology, Mysore</tspan>.
  </text>
  <text x="32" y="102" fill="#CBD5E1" font-family="system-ui, -apple-system, sans-serif" font-size="14">
    Passionate about <tspan fill="#38BDF8" font-weight="600">Full-Stack Development</tspan>, <tspan fill="#A78BFA" font-weight="600">Artificial Intelligence</tspan>, and building practical real-world software.
  </text>
  <text x="32" y="132" fill="#CBD5E1" font-family="system-ui, -apple-system, sans-serif" font-size="14">
    Bridging engineering, <tspan fill="#4ADE80" font-weight="600">Product Testing</tspan>, and <tspan fill="#FACC15" font-weight="600">Digital Marketing</tspan> to ship reliable products.
  </text>

  <rect x="32" y="156" width="1036" height="44" rx="8" fill="#151020" stroke="#38BDF8" stroke-opacity="0.25" />
  <text x="48" y="182" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12">
    <tspan fill="#4ADE80">●</tspan> LOCATION: <tspan fill="#F8FAFC">{loc}</tspan>   |   <tspan fill="#A78BFA">▸</tspan> GOAL: <tspan fill="#E2E8F0">{goal}</tspan>
  </text>
</svg>
"""


def make_status_panel(cfg: dict) -> str:
    p = cfg["profile"]
    learning = html.escape(p["currently_learning"])
    building = html.escape(p["currently_building"])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 210" width="100%" height="210">
  <rect width="1100" height="210" rx="14" fill="#090711" stroke="#38BDF8" stroke-opacity="0.3" stroke-width="1.5" />

  <!-- Box 1: Exploring -->
  <rect x="20" y="18" width="520" height="80" rx="10" fill="#151020" stroke="#A78BFA" stroke-opacity="0.4">
    <animate attributeName="stroke-opacity" values="0.25;0.75;0.25" dur="4s" repeatCount="indefinite" />
  </rect>
  <circle cx="40" cy="40" r="5" fill="#A78BFA">
    <animate attributeName="r" values="4;6;4" dur="2s" repeatCount="indefinite" />
  </circle>
  <text x="54" y="44" fill="#A78BFA" font-family="ui-monospace, monospace" font-size="12" font-weight="700">[EXPLORING]</text>
  <text x="40" y="72" fill="#E2E8F0" font-family="system-ui, sans-serif" font-size="13">{learning}</text>

  <!-- Box 2: Building -->
  <rect x="560" y="18" width="520" height="80" rx="10" fill="#151020" stroke="#4ADE80" stroke-opacity="0.4">
    <animate attributeName="stroke-opacity" values="0.75;0.25;0.75" dur="4s" repeatCount="indefinite" />
  </rect>
  <circle cx="580" cy="40" r="5" fill="#4ADE80">
    <animate attributeName="r" values="4;6;4" dur="2s" repeatCount="indefinite" />
  </circle>
  <text x="594" y="44" fill="#4ADE80" font-family="ui-monospace, monospace" font-size="12" font-weight="700">[BUILDING]</text>
  <text x="580" y="72" fill="#E2E8F0" font-family="system-ui, sans-serif" font-size="13">{building}</text>

  <!-- Box 3: Collaborating -->
  <rect x="20" y="112" width="520" height="80" rx="10" fill="#151020" stroke="#38BDF8" stroke-opacity="0.4">
    <animate attributeName="stroke-opacity" values="0.3;0.8;0.3" dur="4.5s" repeatCount="indefinite" />
  </rect>
  <circle cx="40" cy="134" r="5" fill="#38BDF8">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite" />
  </circle>
  <text x="54" y="138" fill="#38BDF8" font-family="ui-monospace, monospace" font-size="12" font-weight="700">[COLLABORATING_ON]</text>
  <text x="40" y="166" fill="#E2E8F0" font-family="system-ui, sans-serif" font-size="13">Full-Stack Web Apps, AI-Assisted Tools, QA &amp; Product Testing</text>

  <!-- Box 4: Learning Queue -->
  <rect x="560" y="112" width="520" height="80" rx="10" fill="#151020" stroke="#FACC15" stroke-opacity="0.4">
    <animate attributeName="stroke-opacity" values="0.8;0.3;0.8" dur="4.5s" repeatCount="indefinite" />
  </rect>
  <circle cx="580" cy="134" r="5" fill="#FACC15">
    <animate attributeName="opacity" values="0.3;1;0.3" dur="2.2s" repeatCount="indefinite" />
  </circle>
  <text x="594" y="138" fill="#FACC15" font-family="ui-monospace, monospace" font-size="12" font-weight="700">[LEARNING_QUEUE]</text>
  <text x="580" y="166" fill="#E2E8F0" font-family="system-ui, sans-serif" font-size="13">Applied ML Pipelines, Scalable Backend Systems, Prompt Engineering</text>
</svg>
"""


def make_interests_panel() -> str:
    items = [
        ("Artificial Intelligence", "Applied LLM workflows & Gemini API", "#A78BFA"),
        ("Machine Learning", "Predictive models & data analysis", "#38BDF8"),
        ("Full Stack Development", "End-to-end web apps (React / Next / API)", "#4ADE80"),
        ("Database Systems", "Relational & NoSQL schema design", "#FACC15"),
        ("Computer Networking", "Protocols, architecture & diagnostics", "#38BDF8"),
        ("Digital Marketing", "Product positioning & growth strategy", "#FB5252"),
        ("Prompt Engineering", "Structured prompting & AI evaluation", "#A78BFA"),
    ]
    rows = []
    y = 66
    for idx, (title, desc, color) in enumerate(items):
        delay = f"{idx * 0.3}s"
        rows.append(
            f'<circle cx="42" cy="{y - 4}" r="4.5" fill="{color}">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="2.4s" begin="{delay}" repeatCount="indefinite" />'
            f"</circle>"
            f'<text x="60" y="{y}" fill="#F8FAFC" font-family="ui-monospace, monospace" font-size="13" font-weight="600">{html.escape(title)}</text>'
            f'<text x="340" y="{y}" fill="#94A3B8" font-family="system-ui, sans-serif" font-size="13">{html.escape(desc)}</text>'
        )
        y += 30

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 280" width="100%" height="280">
  <rect width="1100" height="280" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.35" stroke-width="1.5" />
  <rect x="0" y="0" width="1100" height="36" rx="14" fill="#151020" />
  <text x="550" y="22" text-anchor="middle" fill="#38BDF8" font-family="ui-monospace, monospace" font-size="12" font-weight="600">
    MIDNIGHT NEXUS // RESEARCH &amp; DOMAIN MATRIX
  </text>
  {"".join(rows)}
</svg>
"""


def make_projects_panel(cfg: dict) -> str:
    projects = cfg["projects"][:2]
    cards = []
    xs = [20, 560]
    accents = ["#A78BFA", "#38BDF8"]
    for idx, proj in enumerate(projects):
        x = xs[idx]
        accent = accents[idx % len(accents)]
        name = html.escape(proj["name"])
        desc = html.escape(proj["description"])
        status = html.escape(proj["status"])
        stack = html.escape(" • ".join(proj["stack"]))
        cards.append(
            f'<rect x="{x}" y="18" width="520" height="144" rx="12" fill="#151020" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.5">'
            f'<animate attributeName="stroke-opacity" values="0.3;0.85;0.3" dur="4s" begin="{idx * 1.2}s" repeatCount="indefinite" />'
            f"</rect>"
            f'<text x="{x + 22}" y="50" fill="#F8FAFC" font-family="system-ui, sans-serif" font-size="17" font-weight="700">{name}</text>'
            f'<rect x="{x + 390}" y="32" width="110" height="24" rx="12" fill="#090711" stroke="{accent}" stroke-opacity="0.5" />'
            f'<text x="{x + 445}" y="48" text-anchor="middle" fill="{accent}" font-family="ui-monospace, monospace" font-size="11">{status}</text>'
            f'<text x="{x + 22}" y="86" fill="#CBD5E1" font-family="system-ui, sans-serif" font-size="13">{desc}</text>'
            f'<text x="{x + 22}" y="136" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12">STACK: <tspan fill="{accent}">{stack}</tspan></text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 180" width="100%" height="180">
  <rect width="1100" height="180" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.25" stroke-width="1.5" />
  {"".join(cards)}
</svg>
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    (OUT_DIR / "about-panel.svg").write_text(make_about_panel(cfg), encoding="utf-8")
    (OUT_DIR / "status-panel.svg").write_text(make_status_panel(cfg), encoding="utf-8")
    (OUT_DIR / "interests-panel.svg").write_text(make_interests_panel(), encoding="utf-8")
    (OUT_DIR / "projects-panel.svg").write_text(make_projects_panel(cfg), encoding="utf-8")
    print("[OK] Generated animated panels in assets/animated/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
