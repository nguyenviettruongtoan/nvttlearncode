# -*- coding: utf-8 -*-
"""Generate bespoke Light & Dark SVG visual assets for nvttlearncode GitHub Profile."""

from pathlib import Path

OUT = Path(r"C:\DS\nvttlearncode\assets")
OUT.mkdir(parents=True, exist_ok=True)


THEMES = {
    "dark": {
        "bg1": "#0B1220",
        "bg2": "#111B2E",
        "bg3": "#0E2439",
        "card": "#131E33",
        "card_border": "#243554",
        "grid": "#1E304E",
        "accent": "#38BDF8",
        "accent2": "#2DD4BF",
        "accent3": "#818CF8",
        "title": "#F8FAFC",
        "subtitle": "#CBD5E1",
        "muted": "#94A3B8",
        "pill_bg": "#17253D",
        "pill_border": "#2B4369",
        "pill_text": "#E2E8F0",
        "bar_bg": "#1E293B",
        "badge_green_bg": "#0D332B",
        "badge_green_bd": "#1D6F5B",
        "badge_green_tx": "#5EEAD4",
    },
    "light": {
        "bg1": "#F8FAFC",
        "bg2": "#EEF4FA",
        "bg3": "#E2EEF8",
        "card": "#FFFFFF",
        "card_border": "#CBD5E1",
        "grid": "#DCE6F2",
        "accent": "#0284C7",
        "accent2": "#0D9488",
        "accent3": "#4F46E5",
        "title": "#0F172A",
        "subtitle": "#334155",
        "muted": "#475569",
        "pill_bg": "#F1F5F9",
        "pill_border": "#CBD5E1",
        "pill_text": "#1E293B",
        "bar_bg": "#E2E8F0",
        "badge_green_bg": "#ECFDF5",
        "badge_green_bd": "#6EE7B7",
        "badge_green_tx": "#047857",
    },
}


def build_hero(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-label="Nguyen Viet Truong Toan — Data Science Engineer">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg1']}"/>
      <stop offset="55%" stop-color="{t['bg2']}"/>
      <stop offset="100%" stop-color="{t['bg3']}"/>
    </linearGradient>
    <linearGradient id="bar-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="50%" stop-color="{t['accent2']}"/>
      <stop offset="100%" stop-color="{t['accent3']}"/>
    </linearGradient>
    <linearGradient id="glow-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t['accent3']}" stop-opacity="0.02"/>
    </linearGradient>
    <pattern id="grid-{mode}" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t['grid']}" stroke-width="0.8" opacity="0.55"/>
    </pattern>
    <clipPath id="clip-hero-{mode}">
      <rect x="0" y="0" width="1200" height="310" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#clip-hero-{mode})">
    <rect width="1200" height="310" fill="url(#bg-{mode})"/>
    <rect width="1200" height="310" fill="url(#grid-{mode})"/>
    <circle cx="1010" cy="145" r="210" fill="url(#glow-{mode})"/>

    <!-- Top accent bar -->
    <rect x="0" y="0" width="1200" height="4" fill="url(#bar-{mode})"/>

    <!-- Right-side stylized graph + quantitative curve motif -->
    <g transform="translate(830, 38)" opacity="0.92">
      <rect x="0" y="0" width="322" height="234" rx="14" fill="{t['card']}" stroke="{t['card_border']}" stroke-width="1.2" opacity="0.9"/>
      <text x="20" y="28" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" font-weight="600" fill="{t['accent']}">RESEARCH &amp; ENGINEERING TELEMETRY</text>
      <line x1="20" y1="39" x2="302" y2="39" stroke="{t['card_border']}" stroke-width="1"/>

      <!-- Stylized quantitative curve -->
      <path d="M 24 128 C 60 122, 74 96, 108 102 C 142 108, 162 66, 198 72 C 234 78, 256 54, 296 48"
            fill="none" stroke="{t['accent']}" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M 24 138 C 64 134, 86 116, 122 120 C 158 124, 180 98, 220 96 C 254 94, 274 78, 296 74"
            fill="none" stroke="{t['accent2']}" stroke-width="1.8" stroke-dasharray="5 4" stroke-linecap="round"/>

      <!-- Network graph nodes on top of curve -->
      <line x1="108" y1="102" x2="198" y2="72" stroke="{t['accent3']}" stroke-width="1" opacity="0.6"/>
      <line x1="198" y1="72" x2="296" y2="48" stroke="{t['accent3']}" stroke-width="1" opacity="0.6"/>
      <circle cx="108" cy="102" r="4.5" fill="{t['accent']}"/>
      <circle cx="198" cy="72" r="5" fill="{t['accent2']}"/>
      <circle cx="296" cy="48" r="5.5" fill="{t['accent3']}"/>

      <!-- Key verified metrics inside card -->
      <g transform="translate(20, 152)">
        <rect x="0" y="0" width="88" height="62" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
        <text x="12" y="25" font-family="'Segoe UI', Arial, sans-serif" font-size="18" font-weight="700" fill="{t['title']}">3.47M</text>
        <text x="12" y="42" font-family="'Segoe UI', Arial, sans-serif" font-size="10" fill="{t['muted']}">events/sec</text>
        <text x="12" y="54" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5" fill="{t['accent']}">C++17 L3 Book</text>

        <rect x="97" y="0" width="88" height="62" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
        <text x="109" y="25" font-family="'Segoe UI', Arial, sans-serif" font-size="18" font-weight="700" fill="{t['title']}">25×</text>
        <text x="109" y="42" font-family="'Segoe UI', Arial, sans-serif" font-size="10" fill="{t['muted']}">vs SQLite</text>
        <text x="109" y="54" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5" fill="{t['accent2']}">Vector OLAP</text>

        <rect x="194" y="0" width="88" height="62" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
        <text x="206" y="25" font-family="'Segoe UI', Arial, sans-serif" font-size="18" font-weight="700" fill="{t['title']}">36+</text>
        <text x="206" y="42" font-family="'Segoe UI', Arial, sans-serif" font-size="10" fill="{t['muted']}">Public Repos</text>
        <text x="206" y="54" font-family="'Segoe UI', Arial, sans-serif" font-size="9.5" fill="{t['accent3']}">CI Verified</text>
      </g>
    </g>

    <!-- Status Badge -->
    <g transform="translate(52, 42)">
      <rect x="0" y="0" width="335" height="28" rx="14" fill="{t['badge_green_bg']}" stroke="{t['badge_green_bd']}" stroke-width="1"/>
      <circle cx="16" cy="14" r="4.5" fill="{t['accent2']}"/>
      <text x="30" y="18" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" font-weight="600" fill="{t['badge_green_tx']}">OPEN TO DATA SCIENCE · ML · QUANT ROLES</text>
    </g>

    <!-- Name & Headline -->
    <text x="52" y="122" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif" font-size="39" font-weight="800" letter-spacing="0.4" fill="{t['title']}">NGUYỄN VIẾT TRƯỜNG TOÀN</text>
    <text x="52" y="156" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif" font-size="18.5" font-weight="600" fill="{t['accent']}">Data Science Engineer · Quantitative ML &amp; High-Performance Systems</text>

    <!-- University & Degree Line -->
    <text x="52" y="191" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif" font-size="14" fill="{t['subtitle']}">B.S. in Data Science (Completed) → B.Eng. in Data Science (In Progress)</text>
    <text x="52" y="213" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif" font-size="13.5" fill="{t['muted']}">Ho Chi Minh City University of Industry and Trade (HUIT) · Ho Chi Minh City, Vietnam</text>

    <!-- Domain Pills -->
    <g transform="translate(52, 238)">
      <rect x="0" y="0" width="174" height="30" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
      <text x="87" y="19.5" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="600" fill="{t['pill_text']}">Quantitative &amp; FinTech ML</text>

      <rect x="186" y="0" width="166" height="30" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
      <text x="269" y="19.5" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="600" fill="{t['pill_text']}">Causal ML &amp; Graph AI</text>

      <rect x="364" y="0" width="176" height="30" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
      <text x="452" y="19.5" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="600" fill="{t['pill_text']}">C++17 / PyTorch Systems</text>

      <rect x="552" y="0" width="162" height="30" rx="8" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
      <text x="633" y="19.5" text-anchor="middle" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="600" fill="{t['pill_text']}">Vietnamese NLP &amp; CV</text>
    </g>
  </g>
  <rect x="0.75" y="0.75" width="1198.5" height="308.5" rx="16" fill="none" stroke="{t['card_border']}" stroke-width="1.5"/>
</svg>
"""


def build_pillars(mode: str) -> str:
    t = THEMES[mode]
    cards = [
        (
            "01",
            t["accent"],
            "Quantitative Finance &amp; FinTech ML",
            "Risk modeling, market simulation &amp; fraud defense",
            [
                "Conformal Risk Control &amp; Basel III Capital (RAROC)",
                "Rough Volatility (Neural SDE) &amp; Deep Hedging",
                "L3 LOB Microstructure, Hawkes &amp; Safe-PPO RL",
                "DeFi AMM / MEV Simulation &amp; Federated AML",
            ],
        ),
        (
            "02",
            t["accent2"],
            "Causal AI, Graph ML &amp; Applied NLP/CV",
            "Rigorous benchmarks, zero-leakage protocols",
            [
                "Counterfactual Macro ABM &amp; 6-Family Causal ML",
                "Spatio-Temporal GNNs &amp; Stochastic Optimization",
                "Vietnamese LLM Safety (ViPROBE) &amp; QLoRA Tuning",
                "Remote Sensing Segmentation (U-Net + KAN + Mamba)",
            ],
        ),
        (
            "03",
            t["accent3"],
            "High-Performance Systems &amp; MLOps",
            "From mathematical proofs to reproducible production",
            [
                "C++17 + pybind11 Vectorized OLAP &amp; Matching Cores",
                "Learned Indexes &amp; Autoregressive Cardinality Est.",
                "FastAPI, Streamlit, Docker &amp; GitHub Actions CI",
                "Interactive Plotly Dashboards &amp; Reproducible Papers",
            ],
        ),
    ]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="224" viewBox="0 0 1200 224" role="img" aria-label="Core Engineering Pillars">'
    ]
    for idx, (num, col, heading, sub, bullets) in enumerate(cards):
        x = idx * 406
        parts.append(f"""
  <g transform="translate({x}, 6)">
    <rect x="0" y="0" width="388" height="212" rx="14" fill="{t['card']}" stroke="{t['card_border']}" stroke-width="1.3"/>
    <rect x="0" y="0" width="388" height="4" rx="2" fill="{col}"/>
    <rect x="20" y="20" width="34" height="24" rx="6" fill="{t['pill_bg']}" stroke="{col}" stroke-width="1.1"/>
    <text x="37" y="36" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="12" font-weight="700" fill="{col}">{num}</text>
    <text x="64" y="37" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15.5" font-weight="700" fill="{t['title']}">{heading}</text>
    <text x="20" y="61" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12" fill="{t['muted']}">{sub}</text>
    <line x1="20" y1="74" x2="368" y2="74" stroke="{t['card_border']}" stroke-width="1"/>
""")
        for b_idx, text in enumerate(bullets):
            y = 98 + b_idx * 27
            parts.append(f"""    <circle cx="26" cy="{y - 4}" r="3" fill="{col}"/>
    <text x="38" y="{y}" font-family="'Segoe UI', -apple-system, sans-serif" font-size="12.5" fill="{t['subtitle']}">{text}</text>
""")
        parts.append("  </g>")
    parts.append("</svg>\n")
    return "".join(parts)


def build_footer(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="82" viewBox="0 0 1200 82" role="img" aria-label="Contact Footer">
  <defs>
    <linearGradient id="fbg-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['bg1']}"/>
      <stop offset="50%" stop-color="{t['bg2']}"/>
      <stop offset="100%" stop-color="{t['bg3']}"/>
    </linearGradient>
    <linearGradient id="fbar-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="50%" stop-color="{t['accent2']}"/>
      <stop offset="100%" stop-color="{t['accent3']}"/>
    </linearGradient>
  </defs>
  <rect x="0.75" y="0.75" width="1198.5" height="80.5" rx="14" fill="url(#fbg-{mode})" stroke="{t['card_border']}" stroke-width="1.3"/>
  <rect x="24" y="76" width="1152" height="3" rx="1.5" fill="url(#fbar-{mode})"/>
  <text x="600" y="36" text-anchor="middle" font-family="'Segoe UI', -apple-system, sans-serif" font-size="15.5" font-weight="700" fill="{t['title']}">Building Rigorous, Reproducible &amp; High-Performance Data Science Systems</text>
  <text x="600" y="59" text-anchor="middle" font-family="'JetBrains Mono', Consolas, monospace" font-size="11.5" fill="{t['muted']}">nvtt12092005@gmail.com  ·  (+84) 356 082 189  ·  github.com/nvttlearncode  ·  kaggle.com/nvttlearncode</text>
</svg>
"""


def main():
    for mode in ("dark", "light"):
        (OUT / f"hero-{mode}.svg").write_text(build_hero(mode), encoding="utf-8")
        (OUT / f"pillars-{mode}.svg").write_text(build_pillars(mode), encoding="utf-8")
        (OUT / f"footer-{mode}.svg").write_text(build_footer(mode), encoding="utf-8")
    print("Generated hero, pillars, footer SVGs (dark & light) in", OUT)


if __name__ == "__main__":
    main()
