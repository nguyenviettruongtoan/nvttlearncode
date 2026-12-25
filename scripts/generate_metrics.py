# -*- coding: utf-8 -*-
"""Generate live GitHub metrics SVGs (dark & light) directly from GitHub API without external services."""

import json
import os
import subprocess
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "nvttlearncode")
OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "card": "#0D1525",
        "card2": "#131E33",
        "border": "#243554",
        "title": "#F8FAFC",
        "subtitle": "#CBD5E1",
        "muted": "#94A3B8",
        "bar_bg": "#1E293B",
        "accent": "#38BDF8",
        "accent2": "#2DD4BF",
        "accent3": "#818CF8",
    },
    "light": {
        "card": "#FFFFFF",
        "card2": "#F8FAFC",
        "border": "#CBD5E1",
        "title": "#0F172A",
        "subtitle": "#334155",
        "muted": "#475569",
        "bar_bg": "#E2E8F0",
        "accent": "#0284C7",
        "accent2": "#0D9488",
        "accent3": "#4F46E5",
    },
}

LANG_COLORS = {
    "Python": "#3572A5",
    "C++": "#F34B7D",
    "Jupyter Notebook": "#DA5B0B",
    "JavaScript": "#F1E05A",
    "HTML": "#E34C26",
    "Java": "#B07219",
    "C#": "#178600",
    "GDScript": "#355570",
    "Shell": "#89E051",
    "CSS": "#563D7C",
    "Solidity": "#AA6746",
}


def get_token() -> str | None:
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok
    try:
        proc = subprocess.run(
            ["git", "credential", "fill"],
            input="protocol=https\nhost=github.com\n\n",
            text=True,
            capture_output=True,
            check=True,
        )
        for line in proc.stdout.splitlines():
            if line.startswith("password="):
                return line.split("=", 1)[1].strip()
    except Exception:
        pass
    return None


def gh_get(url: str, token: str | None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "nvttlearncode-profile-metrics",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())


def fetch_metrics():
    token = get_token()
    user = gh_get(f"https://api.github.com/users/{USERNAME}", token)
    repos = gh_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner&sort=updated",
        token,
    )
    public_repos = [r for r in repos if not r.get("private")]
    total_stars = sum(r.get("stargazers_count", 0) for r in public_repos)
    total_forks = sum(r.get("forks_count", 0) for r in public_repos)

    lang_weights: Counter[str] = Counter()
    topics_set = set()
    for r in public_repos:
        if r["name"].lower() == USERNAME.lower():
            continue
        for tp in r.get("topics", []):
            topics_set.add(tp)
        # Normalize per-repo language share (each repo sums to 1.0) so one generated script
        # or game asset file cannot distort the multi-project Data Science & C++ footprint.
        try:
            ldata = gh_get(r["languages_url"], token)
            repo_total = sum(ldata.values())
            if repo_total > 0:
                for k, v in ldata.items():
                    lang_weights[k] += v / repo_total
        except Exception:
            if r.get("language"):
                lang_weights[r["language"]] += 1.0

    total_weight = sum(lang_weights.values()) or 1.0
    top_langs = []
    for lang, w in lang_weights.most_common(6):
        pct = 100.0 * w / total_weight
        top_langs.append((lang, pct, LANG_COLORS.get(lang, "#64748B")))

    return {
        "public_repos": len(public_repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "distinct_topics": len(topics_set),
        "languages_used": len(lang_weights),
        "top_langs": top_langs,
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d UTC"),
        "followers": user.get("followers", 0),
    }


def render_metrics_svg(data: dict, mode: str) -> str:
    t = THEMES[mode]
    langs = data["top_langs"]

    # Stacked progress bar segments (width 520)
    bar_w = 520.0
    x_cursor = 0.0
    bar_rects = []
    for idx, (lang, pct, col) in enumerate(langs):
        seg_w = max(bar_w * (pct / 100.0), 4.0)
        if idx == len(langs) - 1:
            seg_w = max(bar_w - x_cursor, 4.0)
        bar_rects.append(
            f'<rect x="{x_cursor:.1f}" y="0" width="{seg_w:.1f}" height="12" fill="{col}"/>'
        )
        x_cursor += seg_w

    # 2-column legend for top 6 languages
    legend_svg = []
    for idx, (lang, pct, col) in enumerate(langs):
        col_i = idx % 2
        row_i = idx // 2
        lx = col_i * 265
        ly = row_i * 28
        legend_svg.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<circle cx="6" cy="7" r="5" fill="{col}"/>'
            f'<text x="18" y="11" font-family="\'Segoe UI\', Arial, sans-serif" font-size="12.5" font-weight="600" fill="{t["subtitle"]}">{lang}</text>'
            f'<text x="242" y="11" text-anchor="end" font-family="\'JetBrains Mono\', Consolas, monospace" font-size="12" fill="{t["muted"]}">{pct:.1f}%</text>'
            f'</g>'
        )

    stats = [
        ("Public Repositories", str(data["public_repos"]), t["accent"]),
        ("Flagship Research Repos", "11+", t["accent2"]),
        ("Languages &amp; Toolchains", str(data["languages_used"]), t["accent3"]),
        ("Technical Topics Indexed", str(data["distinct_topics"]), t["accent"]),
    ]
    stat_boxes = []
    for idx, (label, val, col) in enumerate(stats):
        cx = (idx % 2) * 265
        cy = (idx // 2) * 70
        stat_boxes.append(f"""
      <g transform="translate({cx}, {cy})">
        <rect x="0" y="0" width="252" height="58" rx="10" fill="{t['card2']}" stroke="{t['border']}" stroke-width="1"/>
        <rect x="0" y="10" width="4" height="38" rx="2" fill="{col}"/>
        <text x="18" y="25" font-family="'Segoe UI', Arial, sans-serif" font-size="11.5" fill="{t['muted']}">{label}</text>
        <text x="18" y="47" font-family="'JetBrains Mono', Consolas, monospace" font-size="20" font-weight="700" fill="{t['title']}">{val}</text>
      </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="226" viewBox="0 0 1200 226" role="img" aria-label="GitHub Portfolio Analytics">
  <defs>
    <clipPath id="lang-bar-{mode}">
      <rect x="0" y="0" width="520" height="12" rx="6"/>
    </clipPath>
  </defs>

  <!-- Left panel: Portfolio Snapshot -->
  <g transform="translate(0, 4)">
    <rect x="0.75" y="0.75" width="586" height="218" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.3"/>
    <text x="24" y="34" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15.5" font-weight="700" fill="{t['title']}">Engineering Portfolio Snapshot</text>
    <text x="562" y="34" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{t['muted']}">Synced {data['updated_utc']}</text>
    <line x1="24" y1="48" x2="562" y2="48" stroke="{t['border']}" stroke-width="1"/>
    <g transform="translate(24, 62)">
      {"".join(stat_boxes)}
    </g>
  </g>

  <!-- Right panel: Language Distribution -->
  <g transform="translate(612, 4)">
    <rect x="0.75" y="0.75" width="586" height="218" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.3"/>
    <text x="24" y="34" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15.5" font-weight="700" fill="{t['title']}">Codebase Language Footprint</text>
    <text x="562" y="34" text-anchor="end" font-family="'JetBrains Mono', Consolas, monospace" font-size="11" fill="{t['accent']}">Public Source Code</text>
    <line x1="24" y1="48" x2="562" y2="48" stroke="{t['border']}" stroke-width="1"/>

    <g transform="translate(32, 70)">
      <rect x="0" y="0" width="520" height="12" rx="6" fill="{t['bar_bg']}"/>
      <g clip-path="url(#lang-bar-{mode})">
        {"".join(bar_rects)}
      </g>
    </g>

    <g transform="translate(32, 104)">
      {"".join(legend_svg)}
    </g>
  </g>
</svg>
"""


def main():
    data = fetch_metrics()
    for mode in ("dark", "light"):
        (OUT / f"metrics-{mode}.svg").write_text(render_metrics_svg(data, mode), encoding="utf-8")
    print("Generated metrics SVGs:", json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
