# Deadline Scout 🎄 — Fly.io Hack-mas 2026

A personal agent that lives on a Fly.io Sprite and watches opportunity
deadlines (hackathons, grants), ranking them by urgency in a daily brief.
It uses a **Sprites connector (GitHub)** through the gateway — the
credential never enters the Sprite. Demo data is sample/public only.

## Run on a Sprite
1. Create a Sprite (Fly Free plan) and a GitHub connector in the dashboard;
   attach the connector to the Sprite.
2. Set env: `SPRITES_GATEWAY=http://sprite.internal/v1/gateway` (Sprites 2)
   or `https://api.sprites.dev/v1/gateway` (Sprites 1), and
   `GITHUB_CONNECTION_ID=<your connection id>`.
3. `python3 server.py` — the Sprite URL serves the brief. CLI: `python3 agent.py`.

Locally (no connector) it falls back to the public GitHub API for testing.
Stdlib only, no dependencies. Built during Hack-mas (26 Dec 2026–1 Jan 2027)
by Hugo Lopes / LumiaProAI.
