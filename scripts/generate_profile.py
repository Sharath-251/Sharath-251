#!/usr/bin/env python3
"""Generate README.md from profile.config.json in the MIDNIGHT NEXUS theme."""

import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "profile.config.json"
README_PATH = ROOT / "README.md"


def badge(item: dict) -> str:
    name = quote(item["name"])
    logo = item["logo"]
    color = item["color"]
    return f'![{item["name"]}](https://img.shields.io/badge/{name}-151020?style=flat-square&logo={logo}&logoColor={color})'


def main() -> int:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    p = cfg["profile"]
    t = cfg["tech_stack"]
    projects = cfg["projects"]

    prog_badges = " ".join(badge(x) for x in t["programming"])
    fe_badges = " ".join(badge(x) for x in t["frontend"])
    be_badges = " ".join(badge(x) for x in t["backend"])
    ai_badges = " ".join(badge(x) for x in t["ai_ml"])
    db_badges = " ".join(badge(x) for x in t["databases"])
    cloud_badges = " ".join(badge(x) for x in t["cloud_tools"])

    project_rows = []
    for proj in projects:
        stack_str = " ".join(f"`{s}`" for s in proj["stack"])
        links = f'[GitHub]({proj["repo_url"]})'
        if proj.get("demo_url"):
            links += f' • [Live Demo]({proj["demo_url"]})'
        project_rows.append(
            f'| **{proj["name"]}** | {proj["description"]} | {stack_str} | `{proj["status"]}` | {links} |'
        )
    projects_table = "\n".join(project_rows)

    readme = f"""<!-- MIDNIGHT NEXUS // GitHub Profile README (Generated from profile.config.json) -->

<div align="center">

<img src="./assets/midnight-nexus-hero.svg" width="100%" alt="Midnight Nexus Header Banner" />

<br />

<img src="{p["profile_image"]}" width="135" height="135" style="border-radius: 50%; border: 3px solid #A78BFA;" alt="{p["name"]}" />

<br /><br />

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=3200&pause=1000&color=A78BFA&center=true&vCenter=true&multiline=false&width=680&lines=Full+Stack+Developer+%7C+AI+Enthusiast+%7C+Marketing+%7C+Product+Testing;CS+Engineering+Student+%40+Maharaja+Institute+of+Technology%2C+Mysore;Always+learning.+Always+building." alt="Typing SVG" />
</a>

<br />

<p>
  <a href="{p["linkedin_url"]}">
    <img src="https://img.shields.io/badge/LinkedIn-090711?style=for-the-badge&logo=linkedin&logoColor=38BDF8" alt="LinkedIn" />
  </a>
  <a href="https://github.com/{p["username"]}">
    <img src="https://img.shields.io/badge/GitHub-090711?style=for-the-badge&logo=github&logoColor=A78BFA" alt="GitHub" />
  </a>
  <a href="{p["portfolio_url"]}">
    <img src="https://img.shields.io/badge/Portfolio-090711?style=for-the-badge&logo=vercel&logoColor=FACC15" alt="Portfolio" />
  </a>
  <a href="mailto:{p["email"]}">
    <img src="https://img.shields.io/badge/Email-090711?style=for-the-badge&logo=gmail&logoColor=FB5252" alt="Email" />
  </a>
  <img src="https://komarev.com/ghpvc/?username={p["username"]}&color=A78BFA&style=for-the-badge&label=PROFILE+VIEWS" alt="Profile Views" />
</p>

</div>

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `01 // ABOUT ME`

<div align="center">
  <img src="./assets/animated/about-panel.svg" width="100%" alt="About Me Animated Terminal" />
</div>

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `02 // DEVELOPER STATUS`

<div align="center">
  <img src="./assets/animated/status-panel.svg" width="100%" alt="Developer Status Animated Dashboard" />
</div>

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `03 // TECH STACK`

> Categorized honestly by hands-on usage, familiarity, and active exploration.

<div align="center">

| Domain | Technologies | Status |
| :--- | :--- | :--- |
| **Languages** | {prog_badges} | Familiar / Used |
| **Frontend** | {fe_badges} | Used / Familiar |
| **Backend** | {be_badges} | Exploring / Familiar |
| **AI &amp; ML** | {ai_badges} | Used / Exploring |
| **Databases** | {db_badges} | Familiar / Exploring |
| **Cloud &amp; Tools** | {cloud_badges} | Used |

</div>

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `04 // AREAS OF INTEREST`

<div align="center">
  <img src="./assets/animated/interests-panel.svg" width="100%" alt="Areas of Interest Animated Matrix" />
</div>

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `05 // PROJECT SHOWCASE`

<div align="center">
  <img src="./assets/animated/projects-panel.svg" width="100%" alt="Project Showcase Animated Cards" />
</div>

| Project | Description | Stack | Status | Links |
| :--- | :--- | :--- | :--- | :--- |
{projects_table}

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `06 // GITHUB ANALYTICS & TELEMETRY`

<div align="center">

<a href="https://github.com/{p["username"]}">
  <img height="175" src="https://github-readme-stats.vercel.app/api?username={p["username"]}&show_icons=true&bg_color=090711&title_color=A78BFA&icon_color=38BDF8&text_color=E2E8F0&border_color=151020&hide_border=false" alt="GitHub Stats" />
</a>
<a href="https://github.com/{p["username"]}">
  <img height="175" src="https://github-readme-stats.vercel.app/api/top-langs/?username={p["username"]}&layout=compact&bg_color=090711&title_color=A78BFA&text_color=E2E8F0&border_color=151020&hide_border=false" alt="Top Languages" />
</a>

<br /><br />

<a href="https://github.com/{p["username"]}">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user={p["username"]}&background=090711&border=151020&stroke=A78BFA&ring=A78BFA&fire=FB5252&currStreakNum=FACC15&sideNums=38BDF8&currStreakLabel=A78BFA&sideLabels=E2E8F0&dates=94A3B8" alt="GitHub Streak" />
</a>

<br /><br />

<!-- Animated Contribution Snake (Generated via .github/workflows/contribution-snake.yml) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/{p["username"]}/{p["username"]}/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/{p["username"]}/{p["username"]}/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/{p["username"]}/{p["username"]}/output/github-contribution-grid-snake-dark.svg" width="95%" alt="GitHub Contribution Snake Animation" />
</picture>

</div>

<img src="./assets/midnight-nexus-divider.svg" width="100%" alt="Section Divider" />

### `07 // CONNECT WITH ME`

<div align="center">

| Channel | Handle / Destination |
| :--- | :--- |
| **LinkedIn** | [linkedin.com/in/sharath-kumar-aa059a314]({p["linkedin_url"]}) |
| **GitHub** | [github.com/{p["username"]}](https://github.com/{p["username"]}) |
| **Portfolio** | [portfolio-sharath-f7b9.vercel.app]({p["portfolio_url"]}) |
| **Email** | [{p["email"]}](mailto:{p["email"]}) |
| **Location** | {p["location"]} |

</div>

<br />

<div align="center">
  <img src="./assets/midnight-nexus-footer.svg" width="100%" alt="Midnight Nexus Footer" />
</div>
"""

    README_PATH.write_text(readme, encoding="utf-8")
    print(f"[OK] Generated {README_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
