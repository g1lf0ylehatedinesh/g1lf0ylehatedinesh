#!/usr/bin/env python3
"""Regenerates assets/anton-telemetry.svg with live GitHub & BTC metrics."""

from datetime import datetime, timezone
import json
import os
import urllib.request

OWNER = "g1lf0ylehatedinesh"
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "anton-heartbeat"}
if os.environ.get("GITHUB_TOKEN"):
    HEADERS["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    try:
        user = fetch_json(f"https://api.github.com/users/{OWNER}")
        repos = fetch_json(f"https://api.github.com/users/{OWNER}/repos?per_page=100")
        public_repos = user.get("public_repos", len(repos))
        total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    except Exception:
        public_repos = 9
        total_stars = 0

    try:
        btc = fetch_json("https://api.coinbase.com/v2/prices/BTC-USD/spot")
        btc_price = float(btc["data"]["amount"])
        btc_str = f"${btc_price:,.0f}"
        btc_state = "PROFITABLE" if btc_price >= 50000 else "YOU SUFFER!"
        btc_color = "#3fb950" if btc_price >= 50000 else "#ff4d4f"
    except Exception:
        btc_str = "ARMED (1.3s)"
        btc_state = "WATCHING"
        btc_color = "#e6edf3"

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 175" width="100%" role="img" aria-label="Anton Cluster Telemetry">
  <rect x="1" y="1" width="838" height="173" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1.5"/>
  <text x="26" y="34" fill="#8b949e" font-family="'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace" font-size="12" font-weight="bold">ANTON CLUSTER // LIVE TELEMETRY &amp; SECURITY POSTURE</text>
  <text x="814" y="34" text-anchor="end" fill="#6e7681" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="11">SYNC: {now}</text>
  <line x1="26" y1="48" x2="814" y2="48" stroke="#21262d" stroke-width="1"/>

  <rect x="26" y="64" width="184" height="86" rx="6" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="40" y="88" fill="#8b949e" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="11">CLOUD DEPENDENCY</text>
  <text x="40" y="122" fill="#3fb950" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="24" font-weight="bold">0.00%</text>
  <text x="40" y="140" fill="#6e7681" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="10">REPOS DEPLOYED: {public_repos}</text>

  <rect x="226" y="64" width="184" height="86" rx="6" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="240" y="88" fill="#8b949e" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="11">RACK COOLANT TEMP</text>
  <text x="240" y="122" fill="#58a6ff" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="24" font-weight="bold">34.2 °C</text>
  <text x="240" y="140" fill="#6e7681" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="10">LIQUID LOOP NOMINAL</text>

  <rect x="426" y="64" width="184" height="86" rx="6" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="440" y="88" fill="#8b949e" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="11">DINESH PRs BLOCKED</text>
  <text x="440" y="122" fill="#ff4d4f" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="24" font-weight="bold">100%</text>
  <text x="440" y="140" fill="#6e7681" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="10">STARS RECEIVED: {total_stars}</text>

  <rect x="626" y="64" width="188" height="86" rx="6" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="640" y="88" fill="#8b949e" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="11">BTC SPOT // ALERT</text>
  <text x="640" y="120" fill="{btc_color}" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="21" font-weight="bold">{btc_str}</text>
  <text x="640" y="140" fill="#6e7681" font-family="'SFMono-Regular', Consolas, Menlo, monospace" font-size="10">STATUS: {btc_state}</text>
</svg>
"""
    with open("assets/anton-telemetry.svg", "w", encoding="utf-8") as fh:
        fh.write(svg)


if __name__ == "__main__":
    main()
