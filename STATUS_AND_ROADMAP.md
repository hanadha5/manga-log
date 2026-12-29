# Manga Log Status & Roadmap

## Completed Today (Dec 28, 2026)
- Built 3-state JSON tracker (data.json) separating latest_ch, last_notified_ch, and last_read_ch across 5 active series.
- Built silent zero-noise watcher.py and scheduled Mon/Thu GitHub Actions workflow (.github/workflows/check_updates.yml).
- Deployed live dark-mode GitHub Pages dashboard at https://github.io.`n
## Next Upgrades (Post-Launch Downtime)
- Wire MangaDex public REST API polling into watcher.py to auto-increment latest_ch on new releases.
- Add optional Discord DM webhook alert using DISCORD_WEBHOOK_URL stored strictly in GitHub Repo Secrets (never hardcoded).
- Add a quick filter toggle on index.html to show Unread drops only.
