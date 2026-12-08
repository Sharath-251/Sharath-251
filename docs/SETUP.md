# MIDNIGHT NEXUS — Setup & Automation Guide

## 1. Repository Setup
1. Create a **public** GitHub repository named `Sharath-251` (matching your GitHub username).
2. Push this entire directory to `main`:
   ```powershell
   git add .
   git commit -m "Initialize Midnight Nexus GitHub profile ecosystem"
   git branch -M main
   git remote add origin https://github.com/Sharath-251/Sharath-251.git
   git push -u origin main
   ```

## 2. Editing Your Profile
All personal details, tech stack items, and curated projects live in `profile.config.json`.
Whenever you push changes to `profile.config.json`, `.github/workflows/profile-refresh.yml` automatically regenerates `README.md`.

## 3. Automated Workflows
- **GitHub Analytics (`github-analytics.yml`)**: Runs every 6 hours (and via `workflow_dispatch`). Uses `GITHUB_TOKEN` to fetch public repo/star/follower/language stats and updates `assets/generated/stats-card.svg` and `assets/generated/languages-card.svg`.
- **Contribution Snake (`contribution-snake.yml`)**: Runs daily at `00:00 UTC` (and via `workflow_dispatch`) to generate `github-contribution-grid-snake-dark.svg` on the `output` branch.
- **Profile Refresh (`profile-refresh.yml`)**: Regenerates `README.md` when `profile.config.json` is updated.
- **Validation (`validate-profile.yml`)**: Validates all SVG XML files and `README.md` local asset references on every push/PR to `main`.

> Note: GitHub Actions scheduled `cron` workflows may run slightly later than their scheduled time depending on runner load. You can trigger any workflow immediately from the **Actions** tab using **Run workflow**.
