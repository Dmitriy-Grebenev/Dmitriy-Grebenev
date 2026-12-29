#!/usr/bin/env python3
"""Generate the GitHub stats and contribution heatmap SVGs for the profile README.

Usage:
    GITHUB_TOKEN=... python3 scripts/build_stats.py
If GITHUB_TOKEN is not set, `gh auth token` is used as a fallback.
"""

import colorsys
import json
import os
import subprocess
import sys
import urllib.request
from datetime import date
from pathlib import Path

LOGIN = "Dmitriy-Grebenev"
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,monospace"

MONTHS_RU = ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def token() -> str:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok
    try:
        return subprocess.check_output(["gh", "auth", "token"], text=True).strip()
    except Exception:
        sys.exit("GITHUB_TOKEN is not set and `gh auth token` failed")


def fetch() -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={
            "Authorization": f"Bearer {token()}",
            "Content-Type": "application/json",
            "User-Agent": "profile-stats-builder",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode())
    if "errors" in payload:
        sys.exit(payload["errors"])
    return payload["data"]["user"]


def ru_plural(n: int, one: str, few: str, many: str) -> str:
    n = abs(n) % 100
    if 11 <= n <= 19:
        return many
    n %= 10
    if n == 1:
        return one
    if 2 <= n <= 4:
        return few
    return many


def brighten(hex_color: str, min_light: float = 0.55, sat_boost: float = 1.12) -> str:
    """Make a GitHub language color readable on a dark background."""
    if not hex_color or not hex_color.startswith("#") or len(hex_color) != 7:
        hex_color = "#8B5CF6"
    r, g, b = (int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    l = max(l, min_light)
    s = min(1.0, s * sat_boost) if s > 0.05 else s
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return "#{:02X}{:02X}{:02X}".format(round(r * 255), round(g * 255), round(b * 255))


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build_stats(user: dict) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    total_contrib = cal["totalContributions"]
    repos = user["repositories"]["nodes"]
    repo_count = user["repositories"]["totalCount"]
    stars = sum(r["stargazerCount"] for r in repos)

    langs: dict[str, list] = {}
    for repo in repos:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in langs:
                langs[name] = [0, edge["node"]["color"]]
            langs[name][0] += edge["size"]
    ranked = sorted(langs.items(), key=lambda item: -item[1][0])
    top = ranked[:8]
    langs_count = len(langs)
    max_bytes = top[0][1][0] if top else 1

    # 4 stat tiles
    tiles = [
        (str(total_contrib), "публичных вкладов за год"),
        (str(repo_count), ru_plural(repo_count, "публичный репозиторий", "публичных репозитория", "публичных репозиториев")),
        (str(stars), ru_plural(stars, "звезда на проектах", "звезды на проектах", "звёзд на проектах")),
        (str(langs_count), ru_plural(langs_count, "язык в репозиториях", "языка в репозиториях", "языков в репозиториях")),
    ]
    tiles_svg = ""
    tile_w = 209
    for i, (num, label) in enumerate(tiles):
        x = 32 + i * tile_w
        cx = x + tile_w / 2
        tiles_svg += f'''
  <text x="{cx}" y="130" text-anchor="middle" font-family="{FONT}" font-size="44" font-weight="800" fill="url(#stNum)">{esc(num)}</text>
  <text x="{cx}" y="154" text-anchor="middle" font-family="{FONT}" font-size="12.5" fill="#94A3B8">{esc(label)}</text>'''
        if i:
            tiles_svg += f'<path d="M{x} 96 V150" stroke="#2A2550" stroke-width="1"/>'

    rows_svg = ""
    for i, (name, (size, color)) in enumerate(top):
        col = i // 4
        row = i % 4
        cx = 32 + col * 428
        y = 252 + row * 30
        bar_x = cx + 108
        bar_w = 228
        pct = size / max_bytes
        width = max(4.0, round(bar_w * pct, 1))
        label = name.replace("JavaScript", "JavaScript").replace("PowerShell", "PowerShell")
        rows_svg += f'''
  <text x="{cx}" y="{y + 4}" font-family="{FONT}" font-size="13" font-weight="600" fill="#E2E8F0">{esc(label)}</text>
  <rect x="{bar_x}" y="{y - 4}" width="{bar_w}" height="9" rx="4.5" fill="#1B1833"/>
  <rect x="{bar_x}" y="{y - 4}" height="9" rx="4.5" fill="{brighten(color)}" width="{width}">
    <animate attributeName="width" from="0" to="{width}" dur="1.1s" fill="freeze" begin="{0.08 * i:.2f}s"/>
  </rect>
  <text x="{cx + 408}" y="{y + 4}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#7C8BA5">{round(size / sum(v[0] for _, v in ranked) * 100)}%</text>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="368" viewBox="0 0 900 368" fill="none" role="img" aria-label="GitHub в цифрах">
  <defs>
    <linearGradient id="stBg" x1="0" y1="0" x2="900" y2="368" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#0D0B1B"/><stop offset="0.55" stop-color="#121026"/><stop offset="1" stop-color="#0A1420"/>
    </linearGradient>
    <linearGradient id="stStroke" x1="0" y1="0" x2="900" y2="368" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#A78BFA" stop-opacity="0.5"/>
      <stop offset="0.5" stop-color="#2DD4BF" stop-opacity="0.25"/>
      <stop offset="1" stop-color="#F472B6" stop-opacity="0.4"/>
    </linearGradient>
    <linearGradient id="stNum" x1="0" y1="0" x2="900" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#C4B5FD"/><stop offset="0.5" stop-color="#67E8F9"/><stop offset="1" stop-color="#F0ABFC"/>
    </linearGradient>
    <radialGradient id="stGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#8B5CF6" stop-opacity="0.22"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="898" height="366" rx="24" fill="url(#stBg)" stroke="url(#stStroke)" stroke-width="1.5"/>
  <circle cx="120" cy="30" r="190" fill="url(#stGlow)"/>

  <text x="32" y="52" font-family="{FONT}" font-size="20" font-weight="800" fill="#F1F5F9">GitHub в цифрах</text>
  <text x="868" y="51" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="#64748B">@{LOGIN}</text>

  {tiles_svg}

  <path d="M32 180 H868" stroke="#2A2550"/>
  <text x="32" y="212" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="1.4" fill="#A78BFA">ЯЗЫКИ В ПУБЛИЧНЫХ РЕПОЗИТОРИЯХ</text>
  <text x="868" y="212" text-anchor="end" font-family="{FONT}" font-size="11.5" fill="#64748B">по объёму кода · без форков</text>
  {rows_svg}
</svg>
'''


def level(count: int) -> int:
    if count <= 0:
        return 0
    if count <= 1:
        return 1
    if count <= 3:
        return 2
    if count <= 6:
        return 3
    return 4


def build_activity(user: dict) -> str:
    cal = user["contributionsCollection"]["contributionCalendar"]
    total = cal["totalContributions"]
    weeks = cal["weeks"]
    colors = ["#141226", "#2E2466", "#5B3FC4", "#A78BFA", "#2DD4BF"]

    x0, y0, step, size = 64, 78, 15, 12
    cells = ""
    months = ""
    last_month = None
    last_label_x = -100
    for wi, week in enumerate(weeks):
        days = week["contributionDays"]
        first = date.fromisoformat(days[0]["date"])
        month = first.month
        # label the month at the first week that mostly belongs to it
        month_of_week = date.fromisoformat(days[3]["date"]).month if len(days) > 3 else month
        if month_of_week != last_month:
            lx = x0 + wi * step
            if lx - last_label_x >= 34:
                months += f'<text x="{lx}" y="66" font-family="{FONT}" font-size="11" fill="#64748B">{MONTHS_RU[month_of_week - 1]}</text>'
                last_label_x = lx
            last_month = month_of_week
        for di, day in enumerate(days):
            count = day["contributionCount"]
            fill = colors[level(count)]
            if count >= 8:
                fill = "#5EEAD4"
            cx = x0 + wi * step
            cy = y0 + di * step
            tip = f'{day["date"]}: {count}'
            cells += f'<rect x="{cx}" y="{cy}" width="{size}" height="{size}" rx="3" fill="{fill}"><title>{tip}</title></rect>'
    for row, label in ((1, "Пн"), (3, "Ср"), (5, "Пт")):
        months += f'<text x="36" y="{y0 + row * step + 10}" font-family="{FONT}" font-size="10" fill="#64748B">{label}</text>'

    # legend
    legend = ""
    lx = 758
    legend += f'<text x="{lx - 8}" y="206" text-anchor="end" font-family="{FONT}" font-size="10.5" fill="#64748B">меньше</text>'
    for i, c in enumerate(colors):
        legend += f'<rect x="{lx + i * 16}" y="196" width="11" height="11" rx="3" fill="{c}"/>'
    legend += f'<text x="{lx + 5 * 16 + 4}" y="206" font-family="{FONT}" font-size="10.5" fill="#64748B">больше</text>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="226" viewBox="0 0 900 226" fill="none" role="img" aria-label="Публичная активность на GitHub за год">
  <defs>
    <linearGradient id="acBg" x1="0" y1="0" x2="900" y2="226" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#0D0B1B"/><stop offset="0.55" stop-color="#121026"/><stop offset="1" stop-color="#0A1420"/>
    </linearGradient>
    <linearGradient id="acStroke" x1="0" y1="0" x2="900" y2="226" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#A78BFA" stop-opacity="0.5"/>
      <stop offset="0.5" stop-color="#2DD4BF" stop-opacity="0.25"/>
      <stop offset="1" stop-color="#F472B6" stop-opacity="0.4"/>
    </linearGradient>
    <linearGradient id="acNum" x1="0" y1="0" x2="900" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#C4B5FD"/><stop offset="0.5" stop-color="#67E8F9"/><stop offset="1" stop-color="#F0ABFC"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="898" height="224" rx="24" fill="url(#acBg)" stroke="url(#acStroke)" stroke-width="1.5"/>
  <text x="32" y="44" font-family="{FONT}" font-size="20" font-weight="800" fill="#F1F5F9">Публичная активность за год</text>
  <text x="868" y="45" text-anchor="end" font-family="{FONT}" font-size="12.5" fill="#64748B"><tspan font-family="{FONT}" font-size="18" font-weight="800" fill="url(#acNum)">{total}</tspan>  {ru_plural(total, "публичный вклад", "публичных вклада", "публичных вкладов")}</text>
  {months}
  {cells}
  {legend}
</svg>
'''


def main() -> None:
    user = fetch()
    (ASSETS / "stats.svg").write_text(build_stats(user), encoding="utf-8")
    (ASSETS / "activity.svg").write_text(build_activity(user), encoding="utf-8")
    print("updated assets/stats.svg and assets/activity.svg")


if __name__ == "__main__":
    main()
