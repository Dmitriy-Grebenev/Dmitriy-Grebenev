#!/usr/bin/env python3
"""Generate the project showcase SVG cards for the profile README."""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "projects"
OUT.mkdir(parents=True, exist_ok=True)

FONT = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code','Cascadia Code',Consolas,monospace"


def shell(pid, lang, lang_color, title, desc_lines, tags, illustration, title_size=31):
    tag_svgs = []
    x = 32
    for i, tag in enumerate(tags):
        w = int(len(tag) * 6.6 + 24)
        if i == 0:
            fill, stroke, color = "#8B5CF6", "#8B5CF6", "#DDD6FE"
            fill_op, stroke_op = "0.22", "0.55"
        else:
            fill, stroke, color = "#FFFFFF", "#FFFFFF", "#C7D2E5"
            fill_op, stroke_op = "0.05", "0.14"
        tag_svgs.append(
            f'<rect x="{x}" y="282" width="{w}" height="25" rx="12.5" fill="{fill}" fill-opacity="{fill_op}" stroke="{stroke}" stroke-opacity="{stroke_op}"/>'
            f'<text x="{x + w / 2}" y="298.5" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="600" fill="{color}">{tag}</text>'
        )
        x += w + 8
    desc = "".join(
        f'<text x="32" y="{128 + i * 21}" font-family="{FONT}" font-size="14" fill="#B6C0D9">{line}</text>'
        for i, line in enumerate(desc_lines)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="340" viewBox="0 0 640 340" fill="none" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="{pid}bg" x1="0" y1="0" x2="640" y2="340" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#0D0B1B"/>
      <stop offset="0.55" stop-color="#121026"/>
      <stop offset="1" stop-color="#0A1420"/>
    </linearGradient>
    <linearGradient id="{pid}stroke" x1="0" y1="0" x2="640" y2="340" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#A78BFA" stop-opacity="0.55"/>
      <stop offset="0.5" stop-color="#2DD4BF" stop-opacity="0.28"/>
      <stop offset="1" stop-color="#F472B6" stop-opacity="0.42"/>
    </linearGradient>
    <linearGradient id="{pid}title" x1="32" y1="0" x2="300" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#F5F3FF"/>
      <stop offset="0.6" stop-color="#C4B5FD"/>
      <stop offset="1" stop-color="#67E8F9"/>
    </linearGradient>
    <radialGradient id="{pid}glow1" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#8B5CF6" stop-opacity="0.32"/>
      <stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="{pid}glow2" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#2DD4BF" stop-opacity="0.25"/>
      <stop offset="1" stop-color="#2DD4BF" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="{pid}ill"><rect x="0" y="0" width="268" height="244" rx="18"/></clipPath>
  </defs>
  <rect x="1" y="1" width="638" height="338" rx="24" fill="url(#{pid}bg)" stroke="url(#{pid}stroke)" stroke-width="1.5"/>
  <circle cx="60" cy="40" r="150" fill="url(#{pid}glow1)"/>
  <circle cx="600" cy="320" r="160" fill="url(#{pid}glow2)"/>

  <circle cx="38" cy="44" r="4" fill="{lang_color}"/>
  <text x="50" y="48" font-family="{FONT}" font-size="11.5" font-weight="700" letter-spacing="1.3" fill="#94A3B8">{lang.upper()}</text>
  <path d="M592 46 L604 34 M596 34 H604 V42" stroke="#64748B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>

  <text x="32" y="96" font-family="{FONT}" font-size="{title_size}" font-weight="800" letter-spacing="0.2" fill="url(#{pid}title)">{title}</text>
  {desc}
  {"".join(tag_svgs)}

  <g transform="translate(344,64)">
    <g clip-path="url(#{pid}ill)">
      {illustration}
    </g>
    <rect x="0" y="0" width="268" height="244" rx="18" stroke="#FFFFFF" stroke-opacity="0.1" stroke-width="1"/>
  </g>
</svg>
'''


def focus_mode():
    bars = [(28, 22), (58, 34), (88, 28), (118, 48), (148, 40), (178, 58), (208, 46)]
    bar_svg = ""
    for i, (x, h) in enumerate(bars):
        y = 224 - h
        bar_svg += (
            f'<rect x="{x}" y="{y}" width="24" height="{h}" rx="4" fill="url(#fmBar)">'
            f'<animate attributeName="height" values="{h};{h + 6};{h}" dur="{3 + i * 0.35:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y};{y - 6};{y}" dur="{3 + i * 0.35:.2f}s" repeatCount="indefinite"/>'
            f"</rect>"
        )
    return f'''<defs>
  <linearGradient id="fmBar" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#2DD4BF"/><stop offset="1" stop-color="#8B5CF6"/>
  </linearGradient>
</defs>
<rect x="0" y="0" width="268" height="244" fill="#0B0A18"/>
<rect x="0" y="0" width="268" height="34" fill="#131129"/>
<circle cx="16" cy="17" r="4" fill="#F87171"/><circle cx="29" cy="17" r="4" fill="#FBBF24"/><circle cx="42" cy="17" r="4" fill="#34D399"/>
<text x="56" y="21" font-family="{FONT}" font-size="11" font-weight="600" fill="#CBD5E1">Focus Mode</text>
<rect x="218" y="9" width="36" height="16" rx="8" fill="#2DD4BF" fill-opacity="0.18" stroke="#2DD4BF" stroke-opacity="0.6"/>
<text x="236" y="21" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="700" fill="#5EEAD4">ON</text>

<rect x="14" y="48" width="240" height="58" rx="12" fill="#17142F" stroke="#3A3268"/>
<circle cx="39" cy="77" r="14" fill="#8B5CF6" fill-opacity="0.22"/>
<path d="M39 68 L47 72 V78 C47 83 43.5 86 39 87.5 C34.5 86 31 83 31 78 V72 Z" fill="#A78BFA"/>
<text x="62" y="74" font-family="{FONT}" font-size="13" font-weight="700" fill="#F1F5F9">Telegram</text>
<text x="62" y="91" font-family="{MONO}" font-size="10" fill="#F9A8D4">frozen · 00:42</text>
<g transform="translate(226,69)" stroke="#F472B6" stroke-width="1.6" fill="none">
  <rect x="0" y="7" width="13" height="10" rx="2.5"/>
  <path d="M3 7 V4.5 C3 1.5 10 1.5 10 4.5 V7"/>
</g>

<rect x="14" y="116" width="104" height="30" rx="9" fill="#F43F5E" fill-opacity="0.13" stroke="#F43F5E" stroke-opacity="0.45"/>
<text x="66" y="135" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="600" fill="#FDA4AF">Close app</text>
<rect x="126" y="116" width="128" height="30" rx="9" fill="#2DD4BF" fill-opacity="0.13" stroke="#2DD4BF" stroke-opacity="0.5"/>
<text x="190" y="135" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="600" fill="#5EEAD4">Take a 5 min break</text>

<text x="16" y="174" font-family="{FONT}" font-size="9.5" font-weight="600" letter-spacing="1" fill="#64748B">7-DAY FOCUS</text>
<text x="252" y="174" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="#5EEAD4">+18%</text>
{bar_svg}
<path d="M14 226 H254" stroke="#2A2550" stroke-width="1"/>
{"".join(f'<text x="{x + 12}" y="239" text-anchor="middle" font-family="{FONT}" font-size="8" fill="#475569">{d}</text>' for (x, _), d in zip(bars, ["M", "T", "W", "T", "F", "S", "S"]))}
'''


def happ_split():
    rows = [
        ("Happ tunnel", "happ-xray · active", "#2DD4BF"),
        ("RU IPv4 routes", "8 700 prefixes", "#A78BFA"),
        ("RU IPv6 routes", "2 160 prefixes", "#67E8F9"),
    ]
    row_svg = ""
    for i, (label, value, color) in enumerate(rows):
        y = 96 + i * 23
        row_svg += (
            f'<circle cx="20" cy="{y - 4}" r="3" fill="{color}"/>'
            f'<text x="30" y="{y}" font-family="{FONT}" font-size="10" fill="#71717A">{label}</text>'
            f'<text x="252" y="{y}" text-anchor="end" font-family="{MONO}" font-size="9.5" fill="#E4E4E7">{value}</text>'
            f'<path d="M14 {y + 8} H254" stroke="#1C1C22" stroke-width="1"/>'
        )
    return f'''<rect x="0" y="0" width="268" height="244" fill="#09090B"/>
<rect x="0" y="0" width="268" height="34" fill="#111114"/>
<circle cx="16" cy="17" r="4" fill="#3F3F46"/><circle cx="29" cy="17" r="4" fill="#3F3F46"/><circle cx="42" cy="17" r="4" fill="#3F3F46"/>
<text x="56" y="21" font-family="{FONT}" font-size="11" font-weight="600" fill="#E4E4E7">Happ RU Split</text>
<circle cx="246" cy="17" r="4" fill="#2DD4BF"><animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/></circle>

<text x="16" y="62" font-family="{FONT}" font-size="11" font-weight="600" fill="#D4D4D8">Russian routes go direct</text>
<rect x="200" y="48" width="52" height="26" rx="13" fill="#2DD4BF"/>
<circle cx="238" cy="61" r="9" fill="#09090B"><animate attributeName="cx" values="238;214;238" dur="5s" repeatCount="indefinite"/></circle>
{row_svg}
<rect x="14" y="172" width="240" height="56" rx="11" fill="#101014" stroke="#27272A"/>
<text x="26" y="194" font-family="{MONO}" font-size="9.5" fill="#71717A">ip -4 route replace 5.16.0.0/13</text>
<text x="26" y="211" font-family="{MONO}" font-size="9.5" fill="#5EEAD4">  via 192.168.1.1 dev wlan0 <tspan fill="#A78BFA">proto 66</tspan></text>
'''


def amnezia_split():
    lines = [
        (56, [("$ ", "#2DD4BF"), ("ip route replace 5.16.0.0/13 \\", "#E2E8F0")]),
        (74, [("    via 192.168.1.1 dev wlan0", "#93C5FD")]),
        (100, [("$ ", "#2DD4BF"), ("nft add rule inet filter allow accept", "#E2E8F0")]),
        (124, [("$ ", "#2DD4BF"), ("systemctl enable --now timer", "#E2E8F0")]),
    ]
    text_svg = ""
    for y, parts in lines:
        tsp = "".join(f'<tspan fill="{c}">{t}</tspan>' for t, c in parts)
        text_svg += f'<text x="18" y="{y}" font-family="{MONO}" font-size="10" xml:space="preserve">{tsp}</text>'
    return f'''<rect x="0" y="0" width="268" height="244" fill="#070D14"/>
<rect x="0" y="0" width="268" height="34" fill="#0C1622"/>
<circle cx="16" cy="17" r="4" fill="#F87171"/><circle cx="29" cy="17" r="4" fill="#FBBF24"/><circle cx="42" cy="17" r="4" fill="#34D399"/>
<text x="56" y="21" font-family="{MONO}" font-size="9.5" fill="#64748B">root@linux · amnezia-ru-split</text>
{text_svg}
<path d="M14 142 H254" stroke="#1E293B" stroke-dasharray="4 4"/>
<rect x="14" y="154" width="240" height="76" rx="12" fill="#0D1B22" stroke="#1E4D4D"/>
<circle cx="36" cy="177" r="10" fill="#2DD4BF" fill-opacity="0.18" stroke="#2DD4BF" stroke-opacity="0.6"/>
<path d="M31.5 177 L34.8 180.3 L40.8 173.8" stroke="#5EEAD4" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="54" y="175" font-family="{FONT}" font-size="11" font-weight="700" fill="#5EEAD4">RU subnets → direct</text>
<text x="54" y="190" font-family="{FONT}" font-size="9" fill="#64748B">kill-switch permits applied</text>
<circle cx="36" cy="211" r="10" fill="#8B5CF6" fill-opacity="0.18" stroke="#8B5CF6" stroke-opacity="0.55"/>
<path d="M31.5 211 H40.5 M37.5 207.5 L41 211 L37.5 214.5" stroke="#C4B5FD" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<text x="54" y="209" font-family="{FONT}" font-size="11" font-weight="700" fill="#C4B5FD">Everything else → VPN</text>
<text x="54" y="223" font-family="{FONT}" font-size="9" fill="#64748B">systemd timer · 15 s reconcile</text>
'''


def aurora_xfce():
    return f'''<defs>
  <linearGradient id="axSky" x1="0" y1="0" x2="268" y2="244" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#160A2E"/><stop offset="0.55" stop-color="#231147"/><stop offset="1" stop-color="#0B1B2A"/>
  </linearGradient>
  <radialGradient id="axA" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#8B5CF6" stop-opacity="0.85"/><stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/></radialGradient>
  <radialGradient id="axB" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#2DD4BF" stop-opacity="0.65"/><stop offset="1" stop-color="#2DD4BF" stop-opacity="0"/></radialGradient>
  <radialGradient id="axC" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#F472B6" stop-opacity="0.55"/><stop offset="1" stop-color="#F472B6" stop-opacity="0"/></radialGradient>
  <linearGradient id="axLine" x1="0" y1="0" x2="268" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#2DD4BF"/><stop offset="1" stop-color="#A78BFA"/></linearGradient>
</defs>
<rect x="0" y="0" width="268" height="244" fill="url(#axSky)"/>
<ellipse cx="70" cy="110" rx="130" ry="90" fill="url(#axA)"/>
<ellipse cx="220" cy="150" rx="110" ry="90" fill="url(#axB)"/>
<ellipse cx="170" cy="60" rx="90" ry="60" fill="url(#axC)"/>

<rect x="0" y="0" width="268" height="30" fill="#120926" fill-opacity="0.92"/>
<rect x="0" y="30" width="268" height="2" fill="url(#axLine)"/>
<circle cx="16" cy="15" r="5" fill="#2DD4BF"/>
<rect x="30" y="8" width="30" height="14" rx="7" fill="#A78BFA" fill-opacity="0.3" stroke="#A78BFA" stroke-opacity="0.7"/>
<text x="45" y="18" text-anchor="middle" font-family="{FONT}" font-size="8" font-weight="700" fill="#DDD6FE">1</text>
<circle cx="74" cy="15" r="4" fill="#C4B5FD" fill-opacity="0.35"/><circle cx="90" cy="15" r="4" fill="#C4B5FD" fill-opacity="0.35"/>
<text x="134" y="19" text-anchor="middle" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#EDE9FE">23:47</text>
<circle cx="236" cy="15" r="4" fill="#C4B5FD" fill-opacity="0.5"/><circle cx="250" cy="15" r="4" fill="#C4B5FD" fill-opacity="0.5"/>

<rect x="64" y="48" width="140" height="92" rx="12" fill="#0F0A1F" fill-opacity="0.88" stroke="#A78BFA" stroke-opacity="0.45"/>
<rect x="64" y="48" width="140" height="22" rx="12" fill="#1A1033"/>
<text x="76" y="63" font-family="{MONO}" font-size="8.5" fill="#A78BFA">aurora-violet</text>
<circle cx="190" cy="59" r="3" fill="#F472B6"/>
<text x="76" y="88" font-family="{MONO}" font-size="8.5" fill="#5EEAD4">$ bash install.sh</text>
<text x="76" y="102" font-family="{MONO}" font-size="8.5" fill="#94A3B8">checking XFCE 4.20...</text>
<text x="76" y="116" font-family="{MONO}" font-size="8.5" fill="#C4B5FD">applying Work mode ✓</text>
<text x="76" y="130" font-family="{MONO}" font-size="8.5" fill="#64748B">backup saved</text>

<rect x="90" y="152" width="96" height="26" rx="13" fill="#A78BFA" fill-opacity="0.25" stroke="#A78BFA" stroke-opacity="0.7"/>
<text x="138" y="169" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="#EDE9FE">Work · Wow</text>

<rect x="34" y="204" width="200" height="34" rx="14" fill="#0B0718" fill-opacity="0.75" stroke="#FFFFFF" stroke-opacity="0.1"/>
<rect x="48" y="212" width="18" height="18" rx="5" fill="#8B5CF6"/>
<rect x="74" y="212" width="18" height="18" rx="5" fill="#2DD4BF"/>
<rect x="100" y="212" width="18" height="18" rx="5" fill="#F472B6"/>
<rect x="126" y="212" width="18" height="18" rx="5" fill="#FBBF24"/>
<rect x="152" y="212" width="18" height="18" rx="5" fill="#60A5FA"/>
<rect x="178" y="212" width="18" height="18" rx="5" fill="#A78BFA" fill-opacity="0.55"/>
'''


def sudoku_slavonic():
    letters = ["а", "в", "г", "д", "є", "ѕ", "з", "и", "ѳ"]
    grid = [
        [0, None, None, None, 1, None, None, None, 2],
        [None, None, 3, None, None, None, 4, None, None],
        [None, 5, None, None, None, 6, None, None, None],
        [None, None, None, 7, None, None, None, 8, None],
        [None, 0, None, None, None, None, None, 3, None],
        [None, 1, None, None, 2, None, None, None, None],
        [None, None, 4, None, None, None, 5, None, None],
        [None, None, None, 6, None, None, None, 7, None],
        [7, None, None, None, None, 8, None, None, 0],
    ]
    cells = []
    X0, Y0, C = 44, 34, 20
    for r in range(9):
        for c in range(9):
            x, y = X0 + c * C, Y0 + r * C
            fill = "#241810" if (r // 3 + c // 3) % 2 == 0 else "#1C120C"
            if (r, c) == (4, 1):
                fill = "#2E2A4A"
            cells.append(f'<rect x="{x}" y="{y}" width="{C}" height="{C}" fill="{fill}" stroke="#4A3820" stroke-width="0.6"/>')
            val = grid[r][c]
            if val is not None:
                color = "#5EEAD4" if (r, c) == (4, 1) else "#F2D08A"
                cells.append(
                    f'<text x="{x + C / 2}" y="{y + 14.5}" text-anchor="middle" font-family="Georgia,\'Times New Roman\',serif" font-size="13" font-weight="700" fill="{color}">{letters[val]}\u0483</text>'
                )
    thick = []
    for i in range(10):
        p = i * C
        w = 2.4 if i % 3 == 0 else 0
        if w:
            thick.append(f'<path d="M{X0 + p} {Y0} V{Y0 + 9 * C} M{X0} {Y0 + p} H{X0 + 9 * C}" stroke="#D4A657" stroke-width="{w}" stroke-linecap="square"/>')
    return f'''<defs>
  <radialGradient id="ssGlow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#D4A657" stop-opacity="0.2"/><stop offset="1" stop-color="#D4A657" stop-opacity="0"/></radialGradient>
</defs>
<rect x="0" y="0" width="268" height="244" fill="#140E0A"/>
<circle cx="134" cy="122" r="150" fill="url(#ssGlow)"/>
<rect x="38" y="28" width="192" height="192" rx="6" fill="#0F0A07" stroke="#D4A657" stroke-opacity="0.35"/>
{"".join(cells)}
{"".join(thick)}
<rect x="{X0 + 1 * C + 0.5}" y="{Y0 + 4 * C + 0.5}" width="{C - 1}" height="{C - 1}" stroke="#5EEAD4" stroke-width="1.4"/>
<text x="134" y="236" text-anchor="middle" font-family="{FONT}" font-size="8.5" font-weight="600" letter-spacing="2.2" fill="#B08A4F">СЛАВЯНСКОЕ СУДОКУ</text>
'''


def aimfulness():
    return f'''<defs>
  <linearGradient id="afBtn" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8B5CF6"/><stop offset="1" stop-color="#6366F1"/></linearGradient>
</defs>
<rect x="0" y="0" width="268" height="244" fill="#0B0A17"/>
<rect x="0" y="0" width="268" height="34" fill="#131129"/>
<circle cx="16" cy="17" r="4" fill="#F87171"/><circle cx="29" cy="17" r="4" fill="#FBBF24"/><circle cx="42" cy="17" r="4" fill="#34D399"/>
<text x="56" y="21" font-family="{FONT}" font-size="11" font-weight="600" fill="#CBD5E1">Aimfulness</text>
<circle cx="246" cy="17" r="4" fill="#2DD4BF"><animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/></circle>

<g opacity="0.9">
  <circle cx="134" cy="108" r="56" fill="#8B5CF6" fill-opacity="0.08" stroke="#8B5CF6" stroke-opacity="0.25" stroke-dasharray="3 5">
    <animate attributeName="r" values="52;62;52" dur="4.5s" repeatCount="indefinite"/>
  </circle>
  <circle cx="134" cy="108" r="40" fill="#8B5CF6" fill-opacity="0.1" stroke="#A78BFA" stroke-opacity="0.4"/>
</g>
<rect x="28" y="64" width="212" height="110" rx="15" fill="#171331" stroke="#8B5CF6" stroke-opacity="0.55"/>
<circle cx="52" cy="86" r="12" fill="#8B5CF6" fill-opacity="0.25"/>
<path d="M52 78 L59 81 V87 C59 91 56 93.5 52 94.5 C48 93.5 45 91 45 87 V81 Z" fill="#A78BFA"/>
<text x="70" y="84" font-family="{FONT}" font-size="11.5" font-weight="700" fill="#F1F5F9">Telegram is launching</text>
<text x="70" y="99" font-family="{FONT}" font-size="9.5" fill="#94A3B8">Close it or take a short break?</text>
<rect x="42" y="118" width="84" height="32" rx="10" fill="#F43F5E" fill-opacity="0.13" stroke="#F43F5E" stroke-opacity="0.5"/>
<text x="84" y="138" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="600" fill="#FDA4AF">Close app</text>
<rect x="134" y="118" width="92" height="32" rx="10" fill="#2DD4BF" fill-opacity="0.14" stroke="#2DD4BF" stroke-opacity="0.55"/>
<text x="180" y="138" text-anchor="middle" font-family="{FONT}" font-size="10.5" font-weight="600" fill="#5EEAD4">5 min break</text>

<circle cx="46" cy="212" r="19" fill="none" stroke="#1E293B" stroke-width="4"/>
<circle cx="46" cy="212" r="19" fill="none" stroke="#2DD4BF" stroke-width="4" stroke-linecap="round" stroke-dasharray="86 120" transform="rotate(-90 46 212)"/>
<text x="46" y="215.5" text-anchor="middle" font-family="{MONO}" font-size="8.5" font-weight="700" fill="#5EEAD4">05:00</text>
<text x="78" y="206" font-family="{FONT}" font-size="10.5" font-weight="600" fill="#E2E8F0">Wayland · X11 ready</text>
<text x="78" y="221" font-family="{FONT}" font-size="9" fill="#64748B">monitoring · cooldown timer</text>
'''


cards = [
    (
        "focus-mode",
        "Rust",
        "#DEA584",
        "Focus Mode",
        ["Cross-platform distraction blocker.", "Freezes distracting apps and offers", "a time-boxed break instead."],
        ["Rust", "egui", "Linux · macOS · Windows"],
        focus_mode(),
        31,
    ),
    (
        "happ-ru-split",
        "Go",
        "#00ADD8",
        "Happ RU Split",
        ["Russian IPv4/IPv6 subnets bypass", "the Happ TUN tunnel; everything", "else goes through the VPN."],
        ["Go", "VPN", "Routing"],
        happ_split(),
        31,
    ),
    (
        "amnezia-ru-split",
        "Shell · PowerShell",
        "#89E051",
        "Amnezia RU Split",
        ["RU subnets go direct while the rest", "stays in AmneziaWG. Linux + Windows."],
        ["Linux", "Windows", "nftables"],
        amnezia_split(),
        28,
    ),
    (
        "aurora-violet-xfce",
        "Shell · CSS",
        "#89E051",
        "Aurora Violet XFCE",
        ["Dark violet XFCE 4.20 theme pack:", "panel, GTK, xfwm4, fonts, wallpaper", "and a rollback-safe installer."],
        ["XFCE", "Theme", "Ricing"],
        aurora_xfce(),
        27,
    ),
    (
        "sudoku-slavonic",
        "Python",
        "#3572A5",
        "Sudoku Slavonic",
        ["Cozy Sudoku with Church Slavonic", "numerals and two hand-crafted", "themes, built with PyQt6."],
        ["Python", "PyQt6", "Game"],
        sudoku_slavonic(),
        30,
    ),
    (
        "aimfulness",
        "Python",
        "#3572A5",
        "Aimfulness",
        ["Lightweight Linux focus-mode app.", "Detects blocked apps and prompts to", "close them or take a break."],
        ["Python", "PyQt5", "Wayland"],
        aimfulness(),
        31,
    ),
]

for pid, lang, color, title, desc, tags, ill, ts in cards:
    svg = shell(pid, lang, color, title, desc, tags, ill, ts)
    (OUT / f"{pid}.svg").write_text(svg, encoding="utf-8")
    print("wrote", pid)
