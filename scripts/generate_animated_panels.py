#!/usr/bin/env python3
"""Generate visibly animated Midnight Nexus SVG panels with safe text wrapping and responsive scaling."""

import html
import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "profile.config.json"
OUT_DIR = ROOT / "assets" / "animated"


def wrap_lines(text: str, width: int, max_lines: int = 2) -> list[str]:
    lines = textwrap.wrap(text.strip(), width=width)
    if not lines:
        return [""]
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][: max(0, width - 3)].rstrip() + "..."
    return lines


def make_about_panel(cfg: dict) -> str:
    p = cfg["profile"]
    loc = html.escape(p["location"])
    goal_lines = [html.escape(l) for l in wrap_lines(p["career_goals"], width=86, max_lines=2)]
    goal_line1 = goal_lines[0]
    goal_line2 = goal_lines[1] if len(goal_lines) > 1 else ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 255" width="100%">
  <defs>
    <linearGradient id="abSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090711" stop-opacity="0" />
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="1" />
      <stop offset="100%" stop-color="#090711" stop-opacity="0" />
    </linearGradient>
  </defs>
  <rect width="1100" height="255" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.45" stroke-width="1.5" />
  <rect x="0" y="0" width="1100" height="36" rx="14" fill="#151020" />
  <circle cx="22" cy="18" r="5" fill="#FB5252" />
  <circle cx="40" cy="18" r="5" fill="#FACC15" />
  <circle cx="58" cy="18" r="5" fill="#4ADE80">
    <animate attributeName="r" values="4;6.5;4" dur="1.6s" repeatCount="indefinite" />
  </circle>
  <text x="550" y="22" text-anchor="middle" fill="#A78BFA" font-family="ui-monospace, monospace" font-size="12" font-weight="700">
    nexus@mysore:~$ cat ./profile.md
  </text>
  <rect x="-240" y="35" width="240" height="2.5" fill="url(#abSweep)">
    <animate attributeName="x" values="-240;1100" dur="3.5s" repeatCount="indefinite" />
  </rect>

  <text x="32" y="72" fill="#F8FAFC" font-family="system-ui, -apple-system, sans-serif" font-size="15">
    Computer Science Engineering student at <tspan fill="#A78BFA" font-weight="700">Maharaja Institute of Technology, Mysore</tspan>.
  </text>
  <text x="32" y="102" fill="#CBD5E1" font-family="system-ui, -apple-system, sans-serif" font-size="14">
    Passionate about <tspan fill="#38BDF8" font-weight="700">Full-Stack Development</tspan>, <tspan fill="#A78BFA" font-weight="700">Artificial Intelligence</tspan>, and building practical real-world software.
  </text>
  <text x="32" y="132" fill="#CBD5E1" font-family="system-ui, -apple-system, sans-serif" font-size="14">
    Bridging engineering, <tspan fill="#4ADE80" font-weight="700">Product Testing</tspan>, and <tspan fill="#FACC15" font-weight="700">Digital Marketing</tspan> to ship reliable products.
  </text>

  <rect x="32" y="156" width="1036" height="76" rx="10" fill="#151020" stroke="#38BDF8" stroke-opacity="0.4">
    <animate attributeName="stroke-opacity" values="0.25;0.85;0.25" dur="3s" repeatCount="indefinite" />
  </rect>
  <circle cx="52" cy="180" r="4.5" fill="#4ADE80">
    <animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite" />
  </circle>
  <text x="68" y="184" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12.5">
    LOCATION: <tspan fill="#F8FAFC" font-weight="600">{loc}</tspan>
  </text>
  <text x="68" y="210" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12.5">
    <tspan fill="#A78BFA">▸</tspan> GOAL: <tspan fill="#E2E8F0">{goal_line1} {goal_line2}</tspan>
  </text>
</svg>
"""


def make_status_panel(cfg: dict) -> str:
    p = cfg["profile"]
    cards = [
        ("[EXPLORING]", p["currently_learning"], "#A78BFA", 20, 18, "0s"),
        ("[BUILDING]", p["currently_building"], "#4ADE80", 560, 18, "0.75s"),
        ("[COLLABORATING_ON]", "Full-Stack Web Apps, AI-Assisted Tools, QA & Product Testing", "#38BDF8", 20, 134, "1.5s"),
        ("[LEARNING_QUEUE]", "Applied ML Pipelines, Scalable Backend Systems, Prompt Engineering", "#FACC15", 560, 134, "2.25s"),
    ]
    svg_cards = []
    for label, text, color, x, y, delay in cards:
        lines = [html.escape(l) for l in wrap_lines(text, width=54, max_lines=2)]
        l1 = lines[0]
        l2 = lines[1] if len(lines) > 1 else ""
        svg_cards.append(
            f'<rect x="{x}" y="{y}" width="520" height="100" rx="10" fill="#151020" stroke="{color}" stroke-width="1.5">'
            f'<animate attributeName="stroke-opacity" values="0.25;1;0.25" dur="3s" begin="{delay}" repeatCount="indefinite" />'
            f"</rect>"
            f'<circle cx="{x + 22}" cy="{y + 24}" r="5" fill="{color}">'
            f'<animate attributeName="r" values="3.5;6.5;3.5" dur="1.6s" begin="{delay}" repeatCount="indefinite" />'
            f"</circle>"
            f'<text x="{x + 38}" y="{y + 28}" fill="{color}" font-family="ui-monospace, monospace" font-size="12.5" font-weight="700">{label}</text>'
            f'<rect x="{x + 416}" y="{y + 18}" width="82" height="6" rx="3" fill="#090711" />'
            f'<rect x="{x + 416}" y="{y + 18}" width="60" height="6" rx="3" fill="{color}">'
            f'<animate attributeName="width" values="18;78;18" dur="3.4s" begin="{delay}" repeatCount="indefinite" />'
            f"</rect>"
            f'<text x="{x + 22}" y="{y + 58}" fill="#E2E8F0" font-family="system-ui, sans-serif" font-size="13">{l1}</text>'
            f'<text x="{x + 22}" y="{y + 78}" fill="#94A3B8" font-family="system-ui, sans-serif" font-size="12.5">{l2}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 252" width="100%">
  <rect width="1100" height="252" rx="14" fill="#090711" stroke="#38BDF8" stroke-opacity="0.35" stroke-width="1.5" />
  {"".join(svg_cards)}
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
    y = 70
    for idx, (title, desc, color) in enumerate(items):
        delay = f"{idx * 0.25}s"
        rows.append(
            f'<circle cx="42" cy="{y - 4}" r="5" fill="{color}">'
            f'<animate attributeName="r" values="3.5;6.5;3.5" dur="2s" begin="{delay}" repeatCount="indefinite" />'
            f"</circle>"
            f'<text x="62" y="{y}" fill="#F8FAFC" font-family="ui-monospace, monospace" font-size="13.5" font-weight="700">{html.escape(title)}</text>'
            f'<text x="330" y="{y}" fill="#94A3B8" font-family="system-ui, sans-serif" font-size="13">{html.escape(desc)}</text>'
            f'<rect x="850" y="{y - 9}" width="210" height="7" rx="3.5" fill="#151020" />'
            f'<rect x="850" y="{y - 9}" width="140" height="7" rx="3.5" fill="{color}">'
            f'<animate attributeName="width" values="40;200;40" dur="4s" begin="{delay}" repeatCount="indefinite" />'
            f"</rect>"
        )
        y += 30

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 290" width="100%">
  <defs>
    <linearGradient id="intSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#090711" stop-opacity="0" />
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="1" />
      <stop offset="100%" stop-color="#090711" stop-opacity="0" />
    </linearGradient>
  </defs>
  <rect width="1100" height="290" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.45" stroke-width="1.5" />
  <rect x="0" y="0" width="1100" height="38" rx="14" fill="#151020" />
  <text x="550" y="23" text-anchor="middle" fill="#38BDF8" font-family="ui-monospace, monospace" font-size="12" font-weight="700">
    MIDNIGHT NEXUS // RESEARCH &amp; DOMAIN MATRIX
  </text>
  <rect x="-240" y="37" width="240" height="2" fill="url(#intSweep)">
    <animate attributeName="x" values="-240;1100" dur="3.6s" repeatCount="indefinite" />
  </rect>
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
        desc_lines = [html.escape(l) for l in wrap_lines(proj["description"], width=54, max_lines=2)]
        d1 = desc_lines[0]
        d2 = desc_lines[1] if len(desc_lines) > 1 else ""
        status = html.escape(proj["status"])
        stack = html.escape(" • ".join(proj["stack"]))
        cards.append(
            f'<rect x="{x}" y="18" width="520" height="178" rx="12" fill="#151020" stroke="{accent}" stroke-width="1.6">'
            f'<animate attributeName="stroke-opacity" values="0.3;1;0.3" dur="3s" begin="{idx * 1.1}s" repeatCount="indefinite" />'
            f"</rect>"
            f'<circle cx="{x + 26}" cy="44" r="4.5" fill="{accent}">'
            f'<animate attributeName="r" values="3.5;6;3.5" dur="1.8s" begin="{idx * 0.5}s" repeatCount="indefinite" />'
            f"</circle>"
            f'<text x="{x + 40}" y="49" fill="#F8FAFC" font-family="system-ui, sans-serif" font-size="17" font-weight="700">{name}</text>'
            f'<rect x="{x + 378}" y="31" width="122" height="24" rx="12" fill="#090711" stroke="{accent}" stroke-opacity="0.7" />'
            f'<text x="{x + 439}" y="47" text-anchor="middle" fill="{accent}" font-family="ui-monospace, monospace" font-size="11" font-weight="700">{status}</text>'
            f'<text x="{x + 24}" y="86" fill="#CBD5E1" font-family="system-ui, sans-serif" font-size="13">{d1}</text>'
            f'<text x="{x + 24}" y="106" fill="#CBD5E1" font-family="system-ui, sans-serif" font-size="13">{d2}</text>'
            f'<rect x="{x + 24}" y="128" width="472" height="5" rx="2.5" fill="#090711" />'
            f'<rect x="{x + 24}" y="128" width="210" height="5" rx="2.5" fill="{accent}">'
            f'<animate attributeName="x" values="{x + 24};{x + 286};{x + 24}" dur="4s" begin="{idx * 0.8}s" repeatCount="indefinite" />'
            f"</rect>"
            f'<text x="{x + 24}" y="166" fill="#94A3B8" font-family="ui-monospace, monospace" font-size="12">STACK: <tspan fill="{accent}" font-weight="700">{stack}</tspan></text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 214" width="100%">
  <rect width="1100" height="214" rx="14" fill="#090711" stroke="#A78BFA" stroke-opacity="0.35" stroke-width="1.5" />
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
    print("[OK] Generated responsive animated panels with safe text wrapping")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
