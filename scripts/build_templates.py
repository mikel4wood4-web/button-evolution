#!/usr/bin/env python3
"""Build all 10 complete 4-page website templates + master templates hub."""

import html
import json
import os
import re
from pathlib import Path

from template_defs_part1 import TEMPLATES_PART1
from template_defs_part2 import TEMPLATES_PART2
from template_defs_part3 import TEMPLATES_PART3
from template_defs_part4 import TEMPLATES_PART4

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "assets" / "catalog.json"
TEMPLATES_DIR = ROOT / "templates"


def load_catalog():
    with open(CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def get_category_buttons(catalog, category_name):
    items = [item for item in catalog if item["category"] == category_name]
    items.sort(key=lambda x: x["number"])
    buttons = []
    for item in items:
        evo_dir = ROOT / "buttons" / item["id"] / "evolution"
        btn_html = (evo_dir / "index.html").read_text(encoding="utf-8").strip()
        btn_css = (evo_dir / "style.css").read_text(encoding="utf-8").strip()
        btn_js = (evo_dir / "script.js").read_text(encoding="utf-8").strip()
        buttons.append({
            "id": item["id"],
            "number": item["number"],
            "name": item["name"],
            "background": item.get("background", "#191b28"),
            "html": btn_html,
            "css": btn_css,
            "js": btn_js,
        })
    return buttons


def make_button_with_label(btn_html, new_label, extra_attrs=""):
    """Replace visible label inside an evolution button while preserving its structure."""
    # Try replacing inside <span class="be-label">...</span> first
    if 'class="be-label"' in btn_html:
        out = re.sub(
            r'(<span[^>]*class="[^"]*be-label[^"]*"[^>]*>)(.*?)(</span>)',
            lambda m: f"{m.group(1)}{html.escape(new_label)}{m.group(3)}",
            btn_html,
            count=1,
            flags=re.S,
        )
    else:
        out = btn_html
    if extra_attrs:
        out = re.sub(r"<button\b", f"<button {extra_attrs}", out, count=1)
    return out


def render_hero_svg(tpl):
    """Generate a bespoke inline SVG artwork tailored to each template's palette and vibe."""
    accent = tpl["tokens"]["--accent"]
    accent2 = tpl["tokens"]["--accent-2"]
    surface = tpl["tokens"]["--surface"]
    text = tpl["tokens"]["--text"]
    slug = tpl["slug"]
    is_dark = tpl["mode"] == "dark"
    bg_fill = "#0e1726" if is_dark else "#f2f4f8"
    stroke_col = "rgba(255,255,255,0.16)" if is_dark else "rgba(15,23,42,0.14)"

    return f"""<svg class="hero-art-svg" viewBox="0 0 560 400" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(tpl['brand'])} visual showcase">
  <defs>
    <linearGradient id="g-{slug}-1" x1="0" y1="0" x2="560" y2="400" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{accent2}" stop-opacity="0.16"/>
    </linearGradient>
    <linearGradient id="g-{slug}-2" x1="80" y1="40" x2="480" y2="340" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent2}"/>
    </linearGradient>
  </defs>
  <rect width="560" height="400" rx="20" fill="{bg_fill}"/>
  <rect width="560" height="400" rx="20" fill="url(#g-{slug}-1)"/>
  <circle cx="445" cy="92" r="78" fill="{accent}" fill-opacity="0.18"/>
  <circle cx="110" cy="322" r="96" fill="{accent2}" fill-opacity="0.14"/>
  <!-- Browser / Console Frame -->
  <rect x="44" y="42" width="472" height="316" rx="16" fill="{surface}" stroke="{stroke_col}" stroke-width="1.5"/>
  <circle cx="72" cy="68" r="5" fill="{accent}"/>
  <circle cx="90" cy="68" r="5" fill="{accent2}" fill-opacity="0.7"/>
  <circle cx="108" cy="68" r="5" fill="{stroke_col}"/>
  <rect x="140" y="61" width="180" height="14" rx="7" fill="{stroke_col}"/>
  <!-- Metric Pills -->
  <rect x="68" y="102" width="132" height="66" rx="10" fill="url(#g-{slug}-1)" stroke="{stroke_col}"/>
  <rect x="82" y="118" width="60" height="8" rx="4" fill="{text}" fill-opacity="0.35"/>
  <rect x="82" y="136" width="92" height="16" rx="5" fill="{accent}"/>
  <rect x="214" y="102" width="132" height="66" rx="10" fill="url(#g-{slug}-1)" stroke="{stroke_col}"/>
  <rect x="228" y="118" width="66" height="8" rx="4" fill="{text}" fill-opacity="0.35"/>
  <rect x="228" y="136" width="84" height="16" rx="5" fill="{accent2}"/>
  <rect x="360" y="102" width="132" height="66" rx="10" fill="url(#g-{slug}-1)" stroke="{stroke_col}"/>
  <rect x="374" y="118" width="54" height="8" rx="4" fill="{text}" fill-opacity="0.35"/>
  <rect x="374" y="136" width="96" height="16" rx="5" fill="{text}" fill-opacity="0.8"/>
  <!-- Signal Wave / Chart -->
  <rect x="68" y="186" width="424" height="144" rx="12" fill="{bg_fill}" fill-opacity="0.65" stroke="{stroke_col}"/>
  <path d="M92 292 C140 286, 165 232, 215 244 C265 256, 290 206, 342 218 C394 230, 422 198, 468 206" stroke="url(#g-{slug}-2)" stroke-width="4" stroke-linecap="round" fill="none"/>
  <circle cx="215" cy="244" r="6" fill="{accent}"/>
  <circle cx="342" cy="218" r="6" fill="{accent2}"/>
  <circle cx="468" cy="206" r="7" fill="{accent}"/>
  <rect x="92" y="304" width="376" height="8" rx="4" fill="{stroke_col}"/>
</svg>"""


def render_card_svg(tpl, idx):
    accent = tpl["tokens"]["--accent"]
    accent2 = tpl["tokens"]["--accent-2"]
    is_dark = tpl["mode"] == "dark"
    bg = "#141d2e" if is_dark else "#eef1f6"
    shapes = [
        f'<circle cx="110" cy="80" r="46" fill="{accent}" fill-opacity="0.3"/><rect x="168" y="46" width="110" height="68" rx="12" fill="{accent2}" fill-opacity="0.28"/>',
        f'<rect x="52" y="42" width="216" height="76" rx="14" fill="{accent}" fill-opacity="0.2"/><path d="M72 96 L124 62 L176 84 L244 52" stroke="{accent}" stroke-width="4" stroke-linecap="round"/>',
        f'<polygon points="160,26 232,126 88,126" fill="{accent2}" fill-opacity="0.26"/><circle cx="160" cy="84" r="24" fill="{accent}" fill-opacity="0.45"/>',
        f'<circle cx="120" cy="78" r="34" fill="{accent}" fill-opacity="0.35"/><circle cx="195" cy="78" r="34" fill="{accent2}" fill-opacity="0.35"/>',
        f'<rect x="64" y="38" width="56" height="84" rx="10" fill="{accent}" fill-opacity="0.32"/><rect x="132" y="54" width="56" height="68" rx="10" fill="{accent2}" fill-opacity="0.32"/><rect x="200" y="30" width="56" height="92" rx="10" fill="{accent}" fill-opacity="0.5"/>',
        f'<rect x="56" y="46" width="208" height="68" rx="34" fill="{accent2}" fill-opacity="0.22"/><circle cx="104" cy="80" r="22" fill="{accent}"/>',
    ]
    return f'<svg class="card-media-svg" viewBox="0 0 320 156" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="320" height="156" fill="{bg}"/>{shapes[idx % len(shapes)]}</svg>'


def build_base_css(tpl):
    token_lines = "\n".join(f"  {k}: {v};" for k, v in tpl["tokens"].items())
    return f"""/* {tpl['brand']} — {tpl['category']} Design System */
:root {{
{token_lines}
}}

*, *::before, *::after {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{
  margin: 0;
  min-height: 100vh;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-body);
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}}

img, svg {{ max-width: 100%; display: block; }}
a {{ color: inherit; text-decoration: none; }}
button, input, select {{ font: inherit; color: inherit; }}

.skip-link {{
  position: fixed;
  inset-inline-start: 12px;
  top: 12px;
  transform: translateY(-200%);
  background: var(--accent);
  color: var(--accent-ink);
  padding: 10px 16px;
  border-radius: var(--radius-sm);
  z-index: 999;
}}
.skip-link:focus {{ transform: translateY(0); }}

.container {{
  width: min(1200px, calc(100% - 32px));
  margin-inline: auto;
}}

/* Header */
.site-header {{
  position: sticky;
  top: 0;
  z-index: 40;
  border-bottom: 1px solid var(--border);
  background: var(--bg-elevated);
}}
.header-inner {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-height: 68px;
}}
.brand {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 1.1rem;
  letter-spacing: -0.02em;
}}
.brand-mark {{
  width: 34px;
  height: 34px;
  border-radius: var(--radius-sm);
  background: var(--accent);
  color: var(--accent-ink);
  display: grid;
  place-items: center;
  font-weight: 800;
  font-size: 0.95rem;
  flex-shrink: 0;
}}
.brand-sub {{
  display: block;
  font-size: 0.72rem;
  font-weight: 500;
  color: var(--text-muted);
  letter-spacing: 0.02em;
}}
.main-nav {{
  display: flex;
  align-items: center;
  gap: 6px;
}}
.nav-link {{
  padding: 8px 14px;
  border-radius: var(--radius-sm);
  font-size: 0.92rem;
  font-weight: 500;
  color: var(--text-muted);
  transition: color 0.18s ease, background 0.18s ease;
}}
.nav-link:hover, .nav-link.active {{
  color: var(--text);
  background: var(--surface-2);
}}
.header-actions {{
  display: flex;
  align-items: center;
  gap: 8px;
}}
.icon-btn, .btn-outline, .btn-solid {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 40px;
  padding: 8px 16px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  font-weight: 600;
  font-size: 0.88rem;
  transition: transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease, border-color 0.18s ease;
}}
.icon-btn {{
  padding: 8px 12px;
  border: 1px solid var(--border);
  background: var(--surface);
}}
.btn-outline {{
  border: 1px solid var(--border-strong);
  background: transparent;
  color: var(--text);
}}
.btn-outline:hover {{ background: var(--surface-2); }}
.btn-solid {{
  border: 1px solid transparent;
  background: var(--accent);
  color: var(--accent-ink);
}}
.btn-solid:hover {{ filter: brightness(1.06); transform: translateY(-1px); }}
.mobile-toggle {{ display: none; }}

/* Hero */
.hero {{
  padding: clamp(44px, 7vw, 88px) 0 clamp(36px, 5vw, 64px);
}}
.hero-grid {{
  display: grid;
  grid-template-columns: 1.08fr 0.92fr;
  gap: clamp(28px, 4vw, 56px);
  align-items: center;
}}
.hero-badge {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  border-radius: var(--radius-pill);
  border: 1px solid var(--border);
  background: var(--surface);
  font-size: 0.78rem;
  font-weight: 600;
  margin-bottom: 18px;
}}
h1 {{
  margin: 0 0 16px;
  font-family: var(--font-display);
  font-size: clamp(2.1rem, 4.4vw, 3.45rem);
  line-height: 1.1;
  letter-spacing: -0.025em;
}}
h2 {{
  margin: 0 0 10px;
  font-family: var(--font-display);
  font-size: clamp(1.5rem, 2.8vw, 2.15rem);
  line-height: 1.2;
  letter-spacing: -0.02em;
}}
h3 {{
  margin: 0 0 8px;
  font-family: var(--font-display);
  font-size: 1.15rem;
}}
.lead {{
  margin: 0 0 26px;
  color: var(--text-muted);
  font-size: 1.06rem;
  max-width: 56ch;
}}
.hero-cta-row {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 14px;
  margin-bottom: 32px;
}}
.hero-stats {{
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
  padding-top: 22px;
  border-top: 1px solid var(--border);
}}
.stat-num {{
  display: block;
  font-family: var(--font-display);
  font-size: 1.45rem;
  font-weight: 700;
}}
.stat-label {{
  font-size: 0.82rem;
  color: var(--text-muted);
}}
.hero-visual {{
  border-radius: var(--radius);
  overflow: hidden;
  border: 1px solid var(--border);
  box-shadow: var(--shadow-card);
  background: var(--surface);
}}
.hero-visual img, .hero-art-svg {{
  width: 100%;
  height: auto;
  object-fit: cover;
}}

/* Sections & Grids */
.section {{ padding: clamp(32px, 5vw, 64px) 0; }}
.section-head {{
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 26px;
}}
.muted {{ color: var(--text-muted); }}
.grid-3 {{
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
}}
.grid-2 {{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}}
.grid-4 {{
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
}}

/* Cards & Panels */
.card, .panel, .kpi-card {{
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 22px;
  box-shadow: var(--shadow-card);
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}}
.card:hover {{ box-shadow: var(--shadow-hover); }}
.card-media {{
  margin: -22px -22px 18px;
  border-radius: var(--radius) var(--radius) 0 0;
  overflow: hidden;
  border-bottom: 1px solid var(--border);
  aspect-ratio: 16 / 8;
  background: var(--surface-2);
}}
.card-media img, .card-media-svg {{
  width: 100%;
  height: 100%;
  object-fit: cover;
}}
.tag {{
  display: inline-block;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
  background: var(--surface-2);
  color: var(--accent);
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 10px;
}}
.card-foot {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-top: 16px;
  padding-top: 14px;
  border-top: 1px solid var(--border);
}}
.card-price {{ font-weight: 700; font-size: 1.08rem; }}

/* Interactive Estimator */
.estimator {{
  display: grid;
  grid-template-columns: 1.15fr 0.85fr;
  gap: 24px;
  align-items: center;
}}
.segmented {{
  display: inline-flex;
  padding: 4px;
  border-radius: var(--radius-sm);
  background: var(--surface-2);
  border: 1px solid var(--border);
  gap: 4px;
}}
.seg-btn {{
  padding: 7px 14px;
  border: none;
  border-radius: calc(var(--radius-sm) - 2px);
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  font-weight: 600;
  font-size: 0.85rem;
}}
.seg-btn[aria-pressed="true"] {{
  background: var(--accent);
  color: var(--accent-ink);
}}
.range-input {{
  width: 100%;
  accent-color: var(--accent);
  margin: 12px 0;
}}
.price-box {{
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 24px;
  text-align: center;
}}
.price-big {{
  font-family: var(--font-display);
  font-size: 2.6rem;
  font-weight: 700;
  line-height: 1.1;
  margin: 8px 0;
}}

/* Dashboard Layout */
.dash-shell {{
  display: grid;
  grid-template-columns: 248px minmax(0, 1fr);
  min-height: calc(100vh - 68px);
}}
.sidebar {{
  border-inline-end: 1px solid var(--border);
  background: var(--bg-elevated);
  padding: 20px 16px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}}
.side-link {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  color: var(--text-muted);
  font-weight: 500;
  font-size: 0.92rem;
}}
.side-link:hover, .side-link.active {{
  background: var(--surface-2);
  color: var(--text);
}}
.dash-main {{
  padding: clamp(20px, 3vw, 32px);
  min-width: 0;
}}
.dash-toolbar {{
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  margin-bottom: 22px;
}}
.kpi-label {{ font-size: 0.82rem; color: var(--text-muted); margin-bottom: 6px; }}
.kpi-value {{ font-size: 1.65rem; font-weight: 700; margin-bottom: 6px; }}
.kpi-delta {{ font-size: 0.8rem; font-weight: 600; color: var(--success); }}
.chart-wrap {{
  display: grid;
  grid-template-columns: repeat(7, minmax(0, 1fr));
  align-items: end;
  gap: 12px;
  height: 210px;
  padding-top: 24px;
}}
.chart-col {{
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  height: 100%;
  justify-content: flex-end;
}}
.chart-bar {{
  width: 100%;
  max-width: 44px;
  border-radius: var(--radius-sm) var(--radius-sm) 4px 4px;
  background: linear-gradient(180deg, var(--accent) 0%, var(--accent-2) 100%);
  transition: height 0.35s ease, filter 0.2s ease;
  position: relative;
  cursor: pointer;
}}
.chart-bar:hover {{ filter: brightness(1.15); }}
.chart-day {{ font-size: 0.78rem; color: var(--text-muted); }}
.table-wrap {{ width: 100%; overflow-x: auto; }}
table {{
  width: 100%;
  border-collapse: collapse;
  min-width: 580px;
}}
th, td {{
  text-align: start;
  padding: 12px 14px;
  border-bottom: 1px solid var(--border);
  font-size: 0.9rem;
}}
th {{
  font-size: 0.76rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-muted);
}}
.status-pill {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
  font-size: 0.78rem;
  font-weight: 600;
}}
.status-Active {{ background: rgba(16, 185, 129, 0.16); color: var(--success); }}
.status-Review {{ background: rgba(245, 158, 11, 0.16); color: var(--warning); }}
.status-Paused {{ background: rgba(239, 68, 68, 0.14); color: var(--danger); }}
.input, .select {{
  width: 100%;
  min-height: 42px;
  padding: 9px 13px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-strong);
  background: var(--bg-elevated);
  color: var(--text);
}}
.input:focus, .select:focus {{
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}}

/* Auth / Login Layout */
.auth-shell {{
  min-height: calc(100vh - 68px);
  display: grid;
  grid-template-columns: 1fr 1fr;
  align-items: stretch;
}}
.auth-showcase {{
  padding: clamp(32px, 5vw, 64px);
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 24px;
  border-inline-end: 1px solid var(--border);
  background: var(--bg-elevated);
}}
.auth-form-pane {{
  padding: clamp(24px, 5vw, 64px);
  display: grid;
  place-items: center;
}}
.auth-card {{
  width: min(440px, 100%);
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: clamp(24px, 3vw, 34px);
  box-shadow: var(--shadow-card);
}}
.field {{ margin-bottom: 16px; }}
.field label {{
  display: block;
  font-size: 0.85rem;
  font-weight: 600;
  margin-bottom: 6px;
}}
.pw-wrap {{ position: relative; }}
.pw-toggle {{
  position: absolute;
  inset-inline-end: 8px;
  top: 50%;
  transform: translateY(-50%);
  border: none;
  background: transparent;
  color: var(--text-muted);
  cursor: pointer;
  padding: 6px 8px;
  font-size: 0.8rem;
  font-weight: 600;
}}
.form-msg {{
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.86rem;
  margin-bottom: 14px;
  display: none;
}}
.form-msg.error {{ display: block; background: rgba(239, 68, 68, 0.14); color: var(--danger); border: 1px solid var(--danger); }}
.form-msg.success {{ display: block; background: rgba(16, 185, 129, 0.14); color: var(--success); border: 1px solid var(--success); }}

/* Evolution Button Showcase */
.btn-stage-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
  gap: 16px;
}}
.btn-stage-card {{
  border: 1px solid var(--border);
  border-radius: var(--radius);
  overflow: hidden;
  background: var(--surface);
}}
.btn-stage-canvas {{
  min-height: 118px;
  display: grid;
  place-items: center;
  padding: 20px;
}}
.btn-stage-meta {{
  padding: 12px 14px;
  border-top: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.82rem;
}}

/* Modal & Toast */
dialog.modal {{
  width: min(500px, calc(100% - 28px));
  border: 1px solid var(--border-strong);
  border-radius: var(--radius);
  background: var(--surface);
  color: var(--text);
  padding: 24px;
  box-shadow: 0 24px 64px rgba(0, 0, 0, 0.45);
}}
dialog.modal::backdrop {{ background: rgba(0, 0, 0, 0.55); backdrop-filter: blur(4px); }}
.modal-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}}
.toast {{
  position: fixed;
  bottom: 20px;
  inset-inline-end: 20px;
  padding: 12px 18px;
  border-radius: var(--radius-sm);
  background: var(--text);
  color: var(--bg);
  font-size: 0.88rem;
  font-weight: 600;
  opacity: 0;
  transform: translateY(10px);
  pointer-events: none;
  transition: opacity 0.2s ease, transform 0.2s ease;
  z-index: 100;
}}
.toast.show {{ opacity: 1; transform: translateY(0); }}

/* Footer */
.site-footer {{
  border-top: 1px solid var(--border);
  padding: 28px 0;
  margin-top: 40px;
  color: var(--text-muted);
  font-size: 0.88rem;
}}
.footer-inner {{
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}}

/* Focus & Reduced Motion */
:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 3px; }}
@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{ animation: none !important; transition: none !important; scroll-behavior: auto !important; }}
}}

/* Responsive */
@media (max-width: 980px) {{
  .hero-grid, .estimator, .auth-shell, .dash-shell {{ grid-template-columns: 1fr; }}
  .grid-4 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .sidebar {{ border-inline-end: none; border-bottom: 1px solid var(--border); flex-direction: row; overflow-x: auto; }}
  .auth-showcase {{ border-inline-end: none; border-bottom: 1px solid var(--border); }}
}}
@media (max-width: 680px) {{
  .header-inner {{ gap: 8px; }}
  .brand {{ min-width: 0; font-size: 0.98rem; }}
  .brand-sub {{ display: none; }}
  .header-actions .btn-outline {{ display: none; }}
  .main-nav {{
    display: none;
    position: absolute;
    top: 68px;
    left: 0;
    right: 0;
    flex-direction: column;
    align-items: stretch;
    padding: 12px 16px;
    background: var(--bg-elevated);
    border-bottom: 1px solid var(--border);
  }}
  .main-nav.open {{ display: flex; }}
  .mobile-toggle {{ display: inline-flex; }}
  .grid-3, .grid-2, .grid-4 {{ grid-template-columns: 1fr; }}
  .hero-stats {{ grid-template-columns: 1fr 1fr 1fr; }}
}}

/* Design-Specific Overrides */
{tpl['extra_css'].strip()}
"""


def render_header(tpl, active_page):
    pages = [
        ("index.html", "Home", "home"),
        ("dashboard.html", "Dashboard", "dashboard"),
        ("cards.html", "Cards & UI", "cards"),
        ("login.html", "Login", "login"),
    ]
    links = []
    for href, label, key in pages:
        cls = "nav-link active" if key == active_page else "nav-link"
        aria = ' aria-current="page"' if key == active_page else ""
        links.append(f'<a class="{cls}" href="{href}"{aria}>{label}</a>')
    nav_html = "\n        ".join(links)
    initial = tpl["brand"][0].upper()
    return f"""  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html">
        <span class="brand-mark" data-config="brand-mark">{initial}</span>
        <span>
          <span class="brand-name" data-config="brand-name">{html.escape(tpl['brand'])}</span>
          <span class="brand-sub" data-config="category-label">{html.escape(tpl['category'])}</span>
        </span>
      </a>
      <nav class="main-nav" id="main-nav" aria-label="Primary navigation">
        {nav_html}
      </nav>
      <div class="header-actions">
        <button class="icon-btn" id="dir-toggle" type="button" aria-label="Toggle RTL/LTR direction" title="Switch LTR / RTL">RTL</button>
        <a class="btn-outline" href="../index.html">All 30 Templates</a>
        <button class="icon-btn mobile-toggle" id="mobile-menu-btn" type="button" aria-expanded="false" aria-controls="main-nav" aria-label="Toggle navigation menu">☰</button>
      </div>
    </div>
  </header>"""


def render_footer(tpl):
    return f"""  <footer class="site-footer">
    <div class="container footer-inner">
      <span><strong data-config="brand-name">{html.escape(tpl['brand'])}</strong> · {html.escape(tpl['category'])} Website Template</span>
      <span>Built from Button Evolution by ZoZoPeak · Pure HTML/CSS/JS</span>
    </div>
  </footer>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>"""


def render_head(tpl, title, description):
    return f"""<!doctype html>
<html lang="en" dir="ltr" data-template="{tpl['slug']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{html.escape(description)}">
  <title>{html.escape(title)}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{tpl['fonts_url']}">
  <link rel="stylesheet" href="styles/theme.css">
  <link rel="stylesheet" href="styles/buttons.css">
  <script defer src="scripts/buttons.js"></script>
  <script defer src="scripts/app.js"></script>
</head>"""


def build_index_html(tpl, cat_buttons):
    btn_map = {b["id"]: b for b in cat_buttons}
    primary = make_button_with_label(
        btn_map[tpl["primary_btn"]]["html"],
        tpl["hero"]["cta_primary"],
        'id="hero-primary-cta" data-nav="dashboard.html"',
    )
    secondary = make_button_with_label(
        btn_map[tpl["secondary_btn"]]["html"],
        tpl["hero"]["cta_secondary"],
        'id="hero-secondary-cta" data-nav="cards.html"',
    )
    est_cta = make_button_with_label(
        btn_map[tpl["cta_btn"]]["html"],
        "Start Free Trial",
        'id="estimator-cta" data-nav="login.html"',
    )

    stats_html = "\n".join(
        f'<div><span class="stat-num">{html.escape(s["value"])}</span><span class="stat-label">{html.escape(s["label"])}</span></div>'
        for s in tpl["hero"]["stats"]
    )
    features_html = "\n".join(
        f"""<article class="card">
          <span class="tag">{html.escape(f['tag'])}</span>
          <h3>{html.escape(f['title'])}</h3>
          <p class="muted">{html.escape(f['desc'])}</p>
        </article>"""
        for f in tpl["features"]
    )

    return f"""{render_head(tpl, f"{tpl['brand']} — {tpl['category']} Template", tpl['tagline'])}
<body>
{render_header(tpl, "home")}
  <main id="main-content">
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <span class="hero-badge" data-config="hero-eyebrow">{html.escape(tpl['hero']['eyebrow'])}</span>
          <h1 data-config="hero-title">{html.escape(tpl['hero']['title'])}</h1>
          <p class="lead" data-config="hero-subtitle">{html.escape(tpl['hero']['subtitle'])}</p>
          <div class="hero-cta-row">
            {primary}
            {secondary}
          </div>
          <div class="hero-stats">
            {stats_html}
          </div>
        </div>
        <div class="hero-visual" id="hero-visual-slot" data-image-slot="hero">
          {render_hero_svg(tpl)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <div>
            <h2>Designed around {html.escape(tpl['category'])}</h2>
            <p class="muted">Complete multi-page system: Landing, Dashboard, Login, and Interactive Cards.</p>
          </div>
          <a class="btn-outline" href="cards.html">Explore all cards →</a>
        </div>
        <div class="grid-3">
          {features_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="panel estimator">
          <div>
            <span class="tag">INTERACTIVE CONFIGURATOR</span>
            <h2>Estimate your workspace plan</h2>
            <p class="muted">Adjust seats and billing cycle to preview live pricing with instant feedback.</p>
            <div style="margin: 18px 0;">
              <div class="segmented" role="group" aria-label="Billing cycle">
                <button class="seg-btn" type="button" id="bill-monthly" data-billing="monthly" aria-pressed="true">Monthly</button>
                <button class="seg-btn" type="button" id="bill-yearly" data-billing="yearly" aria-pressed="false">Yearly (-20%)</button>
              </div>
            </div>
            <label for="seat-range"><strong>Team seats: <span id="seat-count">10</span></strong></label>
            <input class="range-input" id="seat-range" type="range" min="1" max="50" value="10">
          </div>
          <div class="price-box">
            <span class="tag" id="plan-tier-badge">GROWTH TIER</span>
            <div class="price-big" id="estimated-price">$190</div>
            <p class="muted" id="price-caption">per month · billed monthly</p>
            <div style="margin-top: 16px;">
              {est_cta}
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
{render_footer(tpl)}
</body>
</html>
"""


def build_dashboard_html(tpl, cat_buttons):
    btn_map = {b["id"]: b for b in cat_buttons}
    add_btn = make_button_with_label(
        btn_map[tpl["primary_btn"]]["html"],
        "+ New Entry",
        'id="open-new-entry-btn"',
    )
    dash = tpl["dashboard"]
    kpis_7d = dash["kpis"]["7d"]
    kpi_cards_html = "\n".join(
        f"""<article class="kpi-card" data-kpi-idx="{i}">
            <div class="kpi-label">{html.escape(k['label'])}</div>
            <div class="kpi-value">{html.escape(k['value'])}</div>
            <div class="kpi-delta">{html.escape(k['delta'])}</div>
          </article>"""
        for i, k in enumerate(kpis_7d)
    )
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    bars_html = "\n".join(
        f"""<div class="chart-col">
              <div class="chart-bar" style="height: {val}%;" data-value="{val}" title="{days[i]}: {val}%"></div>
              <span class="chart-day">{days[i]}</span>
            </div>"""
        for i, val in enumerate(dash["chart_series"]["7d"])
    )
    rows_html = "\n".join(
        f"""<tr data-status="{html.escape(r['status'])}">
              <td><strong>{html.escape(r['id'])}</strong></td>
              <td>{html.escape(r['name'])}</td>
              <td>{html.escape(r['owner'])}</td>
              <td><span class="status-pill status-{html.escape(r['status'])}">{html.escape(r['status'])}</span></td>
              <td>{html.escape(r['metric'])}</td>
              <td class="muted">{html.escape(r['updated'])}</td>
            </tr>"""
        for r in dash["rows"]
    )
    dash_json = json.dumps(dash).replace("</", "<\\/")

    return f"""{render_head(tpl, f"Dashboard — {tpl['brand']}", f"{tpl['brand']} interactive dashboard")}
<body>
{render_header(tpl, "dashboard")}
  <div class="dash-shell">
    <aside class="sidebar" aria-label="Dashboard sections">
      <a class="side-link active" href="dashboard.html">Overview <span>●</span></a>
      <a class="side-link" href="cards.html">Components &amp; Cards <span>10</span></a>
      <a class="side-link" href="index.html">Public Landing <span>↗</span></a>
      <a class="side-link" href="login.html">Auth &amp; Access <span>🔒</span></a>
    </aside>
    <main class="dash-main" id="main-content">
      <div class="dash-toolbar">
        <div>
          <h1>{html.escape(dash['title'])}</h1>
          <p class="muted" style="margin:0;">{html.escape(dash['subtitle'])}</p>
        </div>
        <div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;">
          <div class="segmented" role="group" aria-label="Time range">
            <button class="seg-btn" type="button" id="range-7d" data-range="7d" aria-pressed="true">7D</button>
            <button class="seg-btn" type="button" id="range-30d" data-range="30d" aria-pressed="false">30D</button>
            <button class="seg-btn" type="button" id="range-90d" data-range="90d" aria-pressed="false">90D</button>
          </div>
          {add_btn}
        </div>
      </div>

      <section class="grid-4" id="kpi-grid" aria-label="Key metrics" style="margin-bottom:20px;">
        {kpi_cards_html}
      </section>

      <section class="panel" style="margin-bottom:20px;">
        <div class="section-head" style="margin-bottom:8px;">
          <div>
            <h2>Performance Trend</h2>
            <p class="muted" id="chart-readout" style="margin:0;">Hover any bar to inspect daily telemetry index.</p>
          </div>
          <span class="tag" id="active-range-badge">LAST 7 DAYS</span>
        </div>
        <div class="chart-wrap" id="dash-chart" aria-label="Weekly performance bar chart">
          {bars_html}
        </div>
      </section>

      <section class="panel">
        <div class="dash-toolbar" style="margin-bottom:16px;">
          <h2 style="margin:0;">Recent Activity</h2>
          <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
            <label for="dash-search" class="skip-link">Search records</label>
            <input class="input" id="dash-search" type="search" placeholder="Search records or owners..." style="width:220px;">
            <label for="dash-status-filter" class="skip-link">Filter by status</label>
            <select class="select" id="dash-status-filter" style="width:140px;">
              <option value="all">All Statuses</option>
              <option value="Active">Active</option>
              <option value="Review">Review</option>
              <option value="Paused">Paused</option>
            </select>
          </div>
        </div>
        <div class="table-wrap">
          <table id="dash-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Item</th>
                <th>Owner</th>
                <th>Status</th>
                <th>Metric</th>
                <th>Updated</th>
              </tr>
            </thead>
            <tbody id="dash-tbody">
              {rows_html}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  </div>

  <dialog class="modal" id="new-entry-modal" aria-labelledby="new-entry-title">
    <div class="modal-head">
      <h2 id="new-entry-title" style="margin:0;">Add New Record</h2>
      <button class="icon-btn" type="button" id="close-new-entry-btn" aria-label="Close modal">✕</button>
    </div>
    <form id="new-entry-form">
      <div class="field">
        <label for="entry-name">Record Name</label>
        <input class="input" id="entry-name" required placeholder="e.g. Q4 Priority Release">
      </div>
      <div class="field">
        <label for="entry-owner">Owner</label>
        <input class="input" id="entry-owner" required placeholder="e.g. Nadia K.">
      </div>
      <div class="field">
        <label for="entry-status">Status</label>
        <select class="select" id="entry-status">
          <option value="Active">Active</option>
          <option value="Review">Review</option>
          <option value="Paused">Paused</option>
        </select>
      </div>
      <div class="field">
        <label for="entry-metric">Metric Value</label>
        <input class="input" id="entry-metric" required placeholder="e.g. 99.9% or $12,400">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:10px;margin-top:18px;">
        <button class="btn-outline" type="button" id="cancel-new-entry-btn">Cancel</button>
        <button class="btn-solid" type="submit" id="submit-new-entry-btn">Save Record</button>
      </div>
    </form>
  </dialog>

  <script id="dash-data" type="application/json">{dash_json}</script>
{render_footer(tpl)}
</body>
</html>
"""


def build_login_html(tpl, cat_buttons):
    btn_map = {b["id"]: b for b in cat_buttons}
    submit_btn = make_button_with_label(
        btn_map[tpl["cta_btn"]]["html"],
        "Sign In to Workspace",
        'id="auth-submit-btn"',
    )
    submit_btn = submit_btn.replace('type="button"', 'type="submit"')

    return f"""{render_head(tpl, f"Sign In — {tpl['brand']}", f"Sign in or create an account at {tpl['brand']}")}
<body>
{render_header(tpl, "login")}
  <main class="auth-shell" id="main-content">
    <section class="auth-showcase">
      <span class="hero-badge">{html.escape(tpl['category'])} ACCESS</span>
      <h1>Welcome back to {html.escape(tpl['brand'])}.</h1>
      <p class="lead">{html.escape(tpl['tagline'])}</p>
      <div class="hero-visual" id="login-visual-slot" data-image-slot="login">
        {render_hero_svg(tpl)}
      </div>
      <p class="muted" style="font-size:0.88rem;">"Switching our entire product suite to the {html.escape(tpl['category'])} system cut UI onboarding time in half." — Product Design Team</p>
    </section>

    <section class="auth-form-pane">
      <div class="auth-card">
        <div class="segmented" role="tablist" aria-label="Authentication mode" style="width:100%;margin-bottom:22px;">
          <button class="seg-btn" type="button" role="tab" id="tab-signin" data-auth-tab="signin" aria-pressed="true" style="flex:1;">Sign In</button>
          <button class="seg-btn" type="button" role="tab" id="tab-signup" data-auth-tab="signup" aria-pressed="false" style="flex:1;">Create Account</button>
        </div>

        <h2 id="auth-heading" style="margin-bottom:6px;">Sign in to your account</h2>
        <p class="muted" id="auth-sub" style="margin:0 0 18px;font-size:0.9rem;">Enter your credentials or use the demo quick-fill below.</p>

        <div class="form-msg" id="auth-message" role="alert"></div>

        <form id="auth-form" novalidate>
          <div class="field" id="name-field" style="display:none;">
            <label for="auth-name">Full Name</label>
            <input class="input" id="auth-name" type="text" autocomplete="name" placeholder="Yazan Al-Mansoor">
          </div>
          <div class="field">
            <label for="auth-email">Work Email</label>
            <input class="input" id="auth-email" type="email" autocomplete="email" placeholder="you@company.com" required>
          </div>
          <div class="field">
            <label for="auth-password">Password</label>
            <div class="pw-wrap">
              <input class="input" id="auth-password" type="password" autocomplete="current-password" placeholder="Minimum 6 characters" required style="padding-inline-end:68px;">
              <button class="pw-toggle" type="button" id="toggle-pw-btn" aria-label="Show password">Show</button>
            </div>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;font-size:0.86rem;">
            <label style="display:inline-flex;align-items:center;gap:8px;cursor:pointer;">
              <input type="checkbox" id="remember-me" checked> Remember me
            </label>
            <button type="button" id="forgot-pw-btn" style="border:none;background:none;color:var(--accent);cursor:pointer;font-weight:600;">Forgot password?</button>
          </div>
          <div style="display:flex;flex-direction:column;gap:12px;">
            {submit_btn}
            <button class="btn-outline" type="button" id="demo-fill-btn">Fill Demo Credentials</button>
          </div>
        </form>
      </div>
    </section>
  </main>

  <dialog class="modal" id="forgot-modal" aria-labelledby="forgot-title">
    <div class="modal-head">
      <h2 id="forgot-title" style="margin:0;">Reset Password</h2>
      <button class="icon-btn" type="button" id="close-forgot-btn" aria-label="Close modal">✕</button>
    </div>
    <p class="muted">Enter your email address and we will send a secure recovery link.</p>
    <form id="forgot-form">
      <div class="field">
        <label for="forgot-email">Email Address</label>
        <input class="input" id="forgot-email" type="email" required placeholder="you@company.com">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:10px;">
        <button class="btn-outline" type="button" id="cancel-forgot-btn">Cancel</button>
        <button class="btn-solid" type="submit">Send Reset Link</button>
      </div>
    </form>
  </dialog>
{render_footer(tpl)}
</body>
</html>
"""


def build_cards_html(tpl, cat_buttons):
    cards_html_parts = []
    for idx, c in enumerate(tpl["cards"]):
        cards_html_parts.append(f"""<article class="card interactive-card" data-category="{html.escape(c['category'])}" data-card-id="{html.escape(c['id'])}" data-title="{html.escape(c['title'])}" data-desc="{html.escape(c['desc'])}" data-price="{html.escape(c['price'])}" data-meta="{html.escape(c['meta'])}">
          <div class="card-media" data-image-slot="card-{idx + 1}">
            {render_card_svg(tpl, idx)}
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <span class="tag" style="margin:0;">{html.escape(c['badge'])}</span>
            <button class="icon-btn fav-btn" type="button" aria-pressed="false" aria-label="Save {html.escape(c['title'])}" data-fav-id="{html.escape(c['id'])}">☆</button>
          </div>
          <h3>{html.escape(c['title'])}</h3>
          <p class="muted" style="font-size:0.92rem;">{html.escape(c['desc'])}</p>
          <div class="card-foot">
            <div>
              <div class="card-price">{html.escape(c['price'])}</div>
              <div class="muted" style="font-size:0.78rem;">{html.escape(c['meta'])}</div>
            </div>
            <button class="btn-outline quick-view-btn" type="button">Quick View</button>
          </div>
        </article>""")
    cards_grid = "\n".join(cards_html_parts)

    btn_stages = []
    for b in cat_buttons:
        btn_stages.append(f"""<div class="btn-stage-card">
          <div class="btn-stage-canvas" style="background:{html.escape(b['background'])};">
            {b['html']}
          </div>
          <div class="btn-stage-meta">
            <strong>#{b['number']:03d} {html.escape(b['name'])}</strong>
            <span class="muted">Evolution</span>
          </div>
        </div>""")
    btn_stages_html = "\n".join(btn_stages)

    return f"""{render_head(tpl, f"Cards & UI Kit — {tpl['brand']}", f"Interactive cards and 10 Evolution buttons for {tpl['category']}")}
<body>
{render_header(tpl, "cards")}
  <main id="main-content" class="container section">
    <div class="section-head">
      <div>
        <span class="hero-badge">{html.escape(tpl['category'])} COMPONENTS</span>
        <h1>Interactive Cards &amp; UI Kit</h1>
        <p class="muted" style="margin:0;">Filter by category, bookmark favorites, inspect details, and test all 10 Evolution buttons.</p>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
        <span class="icon-btn" id="saved-counter" aria-live="polite">★ Saved: <strong id="saved-count-num">0</strong></span>
        <label for="cards-search" class="skip-link">Search cards</label>
        <input class="input" id="cards-search" type="search" placeholder="Filter cards..." style="width:200px;">
      </div>
    </div>

    <div class="segmented" role="group" aria-label="Filter cards by category" style="margin-bottom:24px;flex-wrap:wrap;">
      <button class="seg-btn card-filter-btn" type="button" data-filter="all" aria-pressed="true">All (6)</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="featured" aria-pressed="false">Featured</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="metrics" aria-pressed="false">Metrics</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="team" aria-pressed="false">Team</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="pricing" aria-pressed="false">Pricing</button>
    </div>

    <section class="grid-3" id="cards-grid" aria-label="Cards gallery">
      {cards_grid}
    </section>

    <section class="section" style="padding-bottom:0;">
      <div class="section-head">
        <div>
          <h2>Included {html.escape(tpl['category'])} Evolution Buttons (10)</h2>
          <p class="muted" style="margin:0;">Every button below is live, zero-dependency, and sourced directly from this repository's Evolution collection.</p>
        </div>
      </div>
      <div class="btn-stage-grid" id="evolution-buttons-grid">
        {btn_stages_html}
      </div>
    </section>
  </main>

  <dialog class="modal" id="card-detail-modal" aria-labelledby="detail-modal-title">
    <div class="modal-head">
      <h2 id="detail-modal-title" style="margin:0;">Card Details</h2>
      <button class="icon-btn" type="button" id="close-detail-btn" aria-label="Close modal">✕</button>
    </div>
    <p id="detail-modal-desc" class="muted"></p>
    <div style="display:flex;justify-content:space-between;align-items:center;padding:14px;border-radius:var(--radius-sm);background:var(--surface-2);margin:16px 0;">
      <strong id="detail-modal-price"></strong>
      <span id="detail-modal-meta" class="muted"></span>
    </div>
    <div style="display:flex;justify-content:flex-end;gap:10px;">
      <button class="btn-outline" type="button" id="close-detail-btn-2">Close</button>
      <a class="btn-solid" href="login.html">Continue</a>
    </div>
  </dialog>
{render_footer(tpl)}
</body>
</html>
"""


APP_JS = r"""/* Interactive Website Template Controller + site-config.json customization hook */
(function () {
  const qs = (s, root = document) => root.querySelector(s);
  const qsa = (s, root = document) => Array.from(root.querySelectorAll(s));

  function showToast(msg) {
    const el = qs("#toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(() => el.classList.remove("show"), 2600);
  }

  // 1. Apply optional site-config.json overrides (used by the Design Agent)
  fetch("site-config.json")
    .then((r) => (r.ok ? r.json() : null))
    .then((cfg) => {
      if (!cfg) return;
      if (cfg.dir === "rtl" || cfg.dir === "ltr") {
        document.documentElement.dir = cfg.dir;
        const dirBtn = qs("#dir-toggle");
        if (dirBtn) dirBtn.textContent = cfg.dir === "rtl" ? "LTR" : "RTL";
      }
      if (cfg.colors) {
        Object.entries(cfg.colors).forEach(([k, v]) => {
          if (v) document.documentElement.style.setProperty(k, v);
        });
      }
      if (cfg.brandName) {
        qsa('[data-config="brand-name"]').forEach((n) => (n.textContent = cfg.brandName));
        qsa('[data-config="brand-mark"]').forEach((n) => (n.textContent = cfg.brandName.trim()[0].toUpperCase()));
      }
      if (cfg.heroTitle) {
        const el = qs('[data-config="hero-title"]');
        if (el) el.textContent = cfg.heroTitle;
      }
      if (cfg.heroSubtitle) {
        const el = qs('[data-config="hero-subtitle"]');
        if (el) el.textContent = cfg.heroSubtitle;
      }
      if (cfg.heroEyebrow) {
        const el = qs('[data-config="hero-eyebrow"]');
        if (el) el.textContent = cfg.heroEyebrow;
      }
      if (cfg.images) {
        Object.entries(cfg.images).forEach(([slot, src]) => {
          if (!src) return;
          const container = qs(`[data-image-slot="${slot}"]`);
          if (container) {
            container.innerHTML = `<img src="${src}" alt="${cfg.brandName || "Custom visual"} ${slot}" loading="lazy">`;
          }
        });
      }
    })
    .catch(() => {});

  // 2. Mobile Nav & RTL Toggle & Evolution Button Navigation
  const mobileBtn = qs("#mobile-menu-btn");
  const mainNav = qs("#main-nav");
  if (mobileBtn && mainNav) {
    mobileBtn.addEventListener("click", () => {
      const open = mainNav.classList.toggle("open");
      mobileBtn.setAttribute("aria-expanded", String(open));
    });
  }

  const dirToggle = qs("#dir-toggle");
  if (dirToggle) {
    dirToggle.addEventListener("click", () => {
      const next = document.documentElement.dir === "rtl" ? "ltr" : "rtl";
      document.documentElement.dir = next;
      dirToggle.textContent = next === "rtl" ? "LTR" : "RTL";
      showToast(`Direction switched to ${next.toUpperCase()}`);
    });
  }

  qsa("[data-nav]").forEach((btn) => {
    btn.addEventListener("click", () => {
      window.location.href = btn.getAttribute("data-nav");
    });
  });

  // 3. Home Page: Interactive Pricing Estimator
  const seatRange = qs("#seat-range");
  const seatCount = qs("#seat-count");
  const priceEl = qs("#estimated-price");
  const captionEl = qs("#price-caption");
  const tierBadge = qs("#plan-tier-badge");
  const billingBtns = qsa("[data-billing]");
  let billingMode = "monthly";

  function updateEstimate() {
    if (!seatRange || !priceEl) return;
    const seats = Number(seatRange.value);
    if (seatCount) seatCount.textContent = String(seats);
    const unit = billingMode === "yearly" ? 15 : 19;
    const total = seats * unit;
    priceEl.textContent = `$${total}`;
    if (captionEl) {
      captionEl.textContent =
        billingMode === "yearly"
          ? "per month · billed annually (20% saved)"
          : "per month · billed monthly";
    }
    if (tierBadge) {
      tierBadge.textContent = seats <= 5 ? "STARTER TIER" : seats <= 25 ? "GROWTH TIER" : "ENTERPRISE TIER";
    }
  }
  if (seatRange) {
    seatRange.addEventListener("input", updateEstimate);
    billingBtns.forEach((b) => {
      b.addEventListener("click", () => {
        billingMode = b.getAttribute("data-billing");
        billingBtns.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        updateEstimate();
      });
    });
    updateEstimate();
  }

  // 4. Dashboard Page: Range Switcher, Chart Hover, Search/Filter, New Entry Modal
  const dashDataEl = qs("#dash-data");
  if (dashDataEl) {
    const dashData = JSON.parse(dashDataEl.textContent);
    const rangeBtns = qsa("[data-range]");
    const rangeBadge = qs("#active-range-badge");
    const chartReadout = qs("#chart-readout");
    const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

    function bindChartHover() {
      qsa(".chart-bar").forEach((bar, i) => {
        bar.addEventListener("mouseenter", () => {
          if (chartReadout) chartReadout.textContent = `${days[i]} index: ${bar.dataset.value}% target capacity`;
        });
      });
    }
    bindChartHover();

    rangeBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const range = btn.getAttribute("data-range");
        rangeBtns.forEach((x) => x.setAttribute("aria-pressed", String(x === btn)));
        const kpis = dashData.kpis[range] || [];
        qsa(".kpi-card").forEach((card, idx) => {
          if (!kpis[idx]) return;
          qs(".kpi-label", card).textContent = kpis[idx].label;
          qs(".kpi-value", card).textContent = kpis[idx].value;
          qs(".kpi-delta", card).textContent = kpis[idx].delta;
        });
        const series = dashData.chart_series[range] || [];
        qsa(".chart-bar").forEach((bar, idx) => {
          if (series[idx] === undefined) return;
          bar.style.height = `${series[idx]}%`;
          bar.dataset.value = String(series[idx]);
        });
        if (rangeBadge) rangeBadge.textContent = `LAST ${range.toUpperCase()}`;
        showToast(`Dashboard updated to ${range.toUpperCase()}`);
      });
    });

    const dashSearch = qs("#dash-search");
    const dashStatus = qs("#dash-status-filter");
    const dashTbody = qs("#dash-tbody");

    function filterTable() {
      if (!dashTbody) return;
      const q = (dashSearch ? dashSearch.value : "").trim().toLowerCase();
      const st = dashStatus ? dashStatus.value : "all";
      qsa("tr", dashTbody).forEach((row) => {
        const text = row.textContent.toLowerCase();
        const rowSt = row.getAttribute("data-status");
        const match = (!q || text.includes(q)) && (st === "all" || rowSt === st);
        row.style.display = match ? "" : "none";
      });
    }
    if (dashSearch) dashSearch.addEventListener("input", filterTable);
    if (dashStatus) dashStatus.addEventListener("change", filterTable);

    const modal = qs("#new-entry-modal");
    const openBtn = qs("#open-new-entry-btn");
    const closeBtn = qs("#close-new-entry-btn");
    const cancelBtn = qs("#cancel-new-entry-btn");
    const entryForm = qs("#new-entry-form");

    if (openBtn && modal) openBtn.addEventListener("click", () => modal.showModal());
    if (closeBtn && modal) closeBtn.addEventListener("click", () => modal.close());
    if (cancelBtn && modal) cancelBtn.addEventListener("click", () => modal.close());
    if (entryForm && modal && dashTbody) {
      entryForm.addEventListener("submit", (e) => {
        e.preventDefault();
        const name = qs("#entry-name").value.trim();
        const owner = qs("#entry-owner").value.trim();
        const status = qs("#entry-status").value;
        const metric = qs("#entry-metric").value.trim();
        if (!name || !owner || !metric) return;
        const id = `NEW-${Math.floor(100 + Math.random() * 899)}`;
        const tr = document.createElement("tr");
        tr.setAttribute("data-status", status);
        tr.innerHTML = `<td><strong>${id}</strong></td><td>${name}</td><td>${owner}</td><td><span class="status-pill status-${status}">${status}</span></td><td>${metric}</td><td class="muted">Just now</td>`;
        dashTbody.prepend(tr);
        entryForm.reset();
        modal.close();
        filterTable();
        showToast(`Added ${id} — ${name}`);
      });
    }
  }

  // 5. Login Page: Tabs, Validation, Password Toggle, Demo Fill, Forgot Modal
  const authForm = qs("#auth-form");
  if (authForm) {
    let authMode = "signin";
    const tabs = qsa("[data-auth-tab]");
    const nameField = qs("#name-field");
    const authHeading = qs("#auth-heading");
    const authMsg = qs("#auth-message");
    const pwInput = qs("#auth-password");
    const togglePw = qs("#toggle-pw-btn");
    const demoBtn = qs("#demo-fill-btn");
    const submitLabel = qs("#auth-submit-btn .be-label") || qs("#auth-submit-btn");

    tabs.forEach((t) => {
      t.addEventListener("click", () => {
        authMode = t.getAttribute("data-auth-tab");
        tabs.forEach((x) => x.setAttribute("aria-pressed", String(x === t)));
        if (nameField) nameField.style.display = authMode === "signup" ? "block" : "none";
        if (authHeading) authHeading.textContent = authMode === "signup" ? "Create your workspace account" : "Sign in to your account";
        if (submitLabel) submitLabel.textContent = authMode === "signup" ? "Create Account" : "Sign In to Workspace";
        if (authMsg) {
          authMsg.className = "form-msg";
          authMsg.textContent = "";
        }
      });
    });

    if (togglePw && pwInput) {
      togglePw.addEventListener("click", () => {
        const isPw = pwInput.type === "password";
        pwInput.type = isPw ? "text" : "password";
        togglePw.textContent = isPw ? "Hide" : "Show";
      });
    }

    if (demoBtn) {
      demoBtn.addEventListener("click", () => {
        if (qs("#auth-name")) qs("#auth-name").value = "Yazan Al-Mansoor";
        qs("#auth-email").value = "yazan@studio.dev";
        qs("#auth-password").value = "Design2026!";
        showToast("Demo credentials filled");
      });
    }

    authForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = qs("#auth-email").value.trim();
      const pw = pwInput.value;
      const name = qs("#auth-name") ? qs("#auth-name").value.trim() : "";

      if (authMode === "signup" && name.length < 2) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "Please enter your full name to create an account.";
        return;
      }
      if (!email || !email.includes("@") || !email.includes(".")) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "Please enter a valid work email address.";
        return;
      }
      if (pw.length < 6) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "Password must be at least 6 characters long.";
        return;
      }
      authMsg.className = "form-msg success";
      authMsg.innerHTML =
        authMode === "signup"
          ? `Account created for <strong>${email}</strong>. <a href="dashboard.html" style="text-decoration:underline;">Open Dashboard →</a>`
          : `Signed in as <strong>${email}</strong>. <a href="dashboard.html" style="text-decoration:underline;">Open Dashboard →</a>`;
      showToast(authMode === "signup" ? "Account created successfully" : "Signed in successfully");
    });

    const forgotModal = qs("#forgot-modal");
    const forgotBtn = qs("#forgot-pw-btn");
    const closeForgot = qs("#close-forgot-btn");
    const cancelForgot = qs("#cancel-forgot-btn");
    const forgotForm = qs("#forgot-form");
    if (forgotBtn && forgotModal) forgotBtn.addEventListener("click", () => forgotModal.showModal());
    if (closeForgot && forgotModal) closeForgot.addEventListener("click", () => forgotModal.close());
    if (cancelForgot && forgotModal) cancelForgot.addEventListener("click", () => forgotModal.close());
    if (forgotForm && forgotModal) {
      forgotForm.addEventListener("submit", (e) => {
        e.preventDefault();
        forgotModal.close();
        showToast("Password reset link sent");
      });
    }
  }

  // 6. Cards Page: Filter, Search, Saved Favorites, Detail Modal
  const cardsGrid = qs("#cards-grid");
  if (cardsGrid) {
    const slug = document.documentElement.getAttribute("data-template") || "tpl";
    const storageKey = `be_saved_${slug}`;
    let saved = new Set(JSON.parse(localStorage.getItem(storageKey) || "[]"));
    const savedNum = qs("#saved-count-num");
    let activeCat = "all";
    const cardsSearch = qs("#cards-search");
    const filterBtns = qsa(".card-filter-btn");

    function syncSavedUI() {
      if (savedNum) savedNum.textContent = String(saved.size);
      qsa(".fav-btn").forEach((btn) => {
        const on = saved.has(btn.dataset.favId);
        btn.setAttribute("aria-pressed", String(on));
        btn.textContent = on ? "★" : "☆";
      });
    }
    syncSavedUI();

    qsa(".fav-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.favId;
        if (saved.has(id)) saved.delete(id);
        else saved.add(id);
        localStorage.setItem(storageKey, JSON.stringify(Array.from(saved)));
        syncSavedUI();
        showToast(saved.has(id) ? "Saved to favorites" : "Removed from favorites");
      });
    });

    function filterCards() {
      const q = (cardsSearch ? cardsSearch.value : "").trim().toLowerCase();
      qsa(".interactive-card", cardsGrid).forEach((card) => {
        const cat = card.getAttribute("data-category");
        const txt = card.textContent.toLowerCase();
        const ok = (activeCat === "all" || cat === activeCat) && (!q || txt.includes(q));
        card.style.display = ok ? "" : "none";
      });
    }

    filterBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeCat = btn.getAttribute("data-filter");
        filterBtns.forEach((x) => x.setAttribute("aria-pressed", String(x === btn)));
        filterCards();
      });
    });
    if (cardsSearch) cardsSearch.addEventListener("input", filterCards);

    const detailModal = qs("#card-detail-modal");
    const closeD1 = qs("#close-detail-btn");
    const closeD2 = qs("#close-detail-btn-2");
    qsa(".quick-view-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const card = btn.closest(".interactive-card");
        if (!card || !detailModal) return;
        qs("#detail-modal-title").textContent = card.dataset.title;
        qs("#detail-modal-desc").textContent = card.dataset.desc;
        qs("#detail-modal-price").textContent = card.dataset.price;
        qs("#detail-modal-meta").textContent = card.dataset.meta;
        detailModal.showModal();
      });
    });
    if (closeD1 && detailModal) closeD1.addEventListener("click", () => detailModal.close());
    if (closeD2 && detailModal) closeD2.addEventListener("click", () => detailModal.close());
  }
})();
"""


def build_template(tpl, catalog):
    out_dir = TEMPLATES_DIR / tpl["slug"]
    (out_dir / "styles").mkdir(parents=True, exist_ok=True)
    (out_dir / "scripts").mkdir(parents=True, exist_ok=True)
    (out_dir / "assets" / "images").mkdir(parents=True, exist_ok=True)

    cat_buttons = get_category_buttons(catalog, tpl.get("button_category", tpl["category"]))

    # Combine all 10 evolution buttons' CSS and JS for this category
    combined_btn_css = "\n\n".join(f"/* {b['id']} */\n{b['css']}" for b in cat_buttons)
    combined_btn_js_parts = []
    for b in cat_buttons:
        js = b["js"].strip()
        if js and "no javascript" not in js.lower():
            combined_btn_js_parts.append(
                f"// {b['id']}\n(function(){{\n  if (!document.querySelector('.be-{b['id']}')) return;\n  try {{\n{js}\n  }} catch (e) {{}}\n}})();"
            )
    combined_btn_js = "\n\n".join(combined_btn_js_parts) or "// All evolution buttons in this category are pure CSS.\n"

    (out_dir / "styles" / "theme.css").write_text(build_base_css(tpl), encoding="utf-8")
    (out_dir / "styles" / "buttons.css").write_text(combined_btn_css, encoding="utf-8")
    (out_dir / "scripts" / "buttons.js").write_text(combined_btn_js, encoding="utf-8")
    (out_dir / "scripts" / "app.js").write_text(APP_JS, encoding="utf-8")

    (out_dir / "index.html").write_text(build_index_html(tpl, cat_buttons), encoding="utf-8")
    (out_dir / "dashboard.html").write_text(build_dashboard_html(tpl, cat_buttons), encoding="utf-8")
    (out_dir / "login.html").write_text(build_login_html(tpl, cat_buttons), encoding="utf-8")
    (out_dir / "cards.html").write_text(build_cards_html(tpl, cat_buttons), encoding="utf-8")

    site_config = {
        "template": tpl["slug"],
        "category": tpl["category"],
        "categoryAr": tpl["category_ar"],
        "brandName": tpl["brand"],
        "brandNameAr": tpl["brand_ar"],
        "dir": "ltr",
        "heroEyebrow": tpl["hero"]["eyebrow"],
        "heroTitle": tpl["hero"]["title"],
        "heroSubtitle": tpl["hero"]["subtitle"],
        "colors": {
            "--accent": tpl["tokens"]["--accent"],
            "--accent-2": tpl["tokens"]["--accent-2"],
        },
        "images": {
            "hero": "",
            "login": "",
            "card-1": "",
            "card-2": "",
            "card-3": "",
            "card-4": "",
            "card-5": "",
            "card-6": "",
        },
        "includedButtons": [b["id"] for b in cat_buttons],
    }
    (out_dir / "site-config.json").write_text(json.dumps(site_config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    readme = f"""# {tpl['brand']} — {tpl['category']} Website Template ({tpl['category_ar']})

Complete, standalone 4-page interactive website template tailored to the **{tpl['category']}** design system from `button-evolution`.

## Pages Included
- `index.html` — Interactive landing page with hero, feature cards, and live pricing estimator
- `dashboard.html` — Interactive dashboard with 7D/30D/90D KPIs, chart, searchable/filterable table, and Add Record modal
- `login.html` — Split-screen Sign In / Create Account page with validation, password toggle, demo quick-fill, and password reset modal
- `cards.html` — Filterable interactive cards gallery with bookmarks, Quick View modal, and all 10 live `{tpl['category']}` Evolution buttons

## Customization
Edit `site-config.json` to change the brand name, hero copy, RTL/LTR direction, accent colors, or drop custom images into `assets/images/` and reference them under `"images"`.
"""
    (out_dir / "README.md").write_text(readme, encoding="utf-8")
    (out_dir / "assets" / "images" / ".gitkeep").write_text("", encoding="utf-8")


def build_hub(all_templates):
    total = len(all_templates)
    light_cnt = sum(1 for t in all_templates if t["mode"] == "light")
    dark_cnt = total - light_cnt
    cards = []
    for tpl in all_templates:
        accent = tpl["tokens"]["--accent"]
        bg = tpl["tokens"]["--bg"]
        fg = tpl["tokens"]["--text"]
        cards.append(f"""<article class="hub-card" data-mode="{tpl['mode']}">
        <div class="hub-swatch" style="background:{bg};color:{fg};border-bottom:3px solid {accent};">
          <span class="hub-num">{tpl['number']}</span>
          <strong style="font-size:1.25rem;">{html.escape(tpl['brand'])}</strong>
          <span style="opacity:0.78;font-size:0.86rem;">{html.escape(tpl['category'])} · {html.escape(tpl['category_ar'])}</span>
        </div>
        <div class="hub-body">
          <p class="hub-desc">{html.escape(tpl['tagline'])}</p>
          <div class="hub-links">
            <a class="hub-btn primary" href="{tpl['slug']}/index.html">Home</a>
            <a class="hub-btn" href="{tpl['slug']}/dashboard.html">Dashboard</a>
            <a class="hub-btn" href="{tpl['slug']}/login.html">Login</a>
            <a class="hub-btn" href="{tpl['slug']}/cards.html">Cards</a>
          </div>
        </div>
      </article>""")

    hub_html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{total} complete multi-page website templates for Button Evolution">
  <title>Button Evolution — {total} Complete Website Templates</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; background: #f8fafc; color: #0f172a; line-height: 1.5; }}
    .wrap {{ width: min(1240px, calc(100% - 32px)); margin: 0 auto; padding: 36px 0 64px; }}
    header {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 16px; margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px; }}
    h1 {{ margin: 0 0 8px; font-size: clamp(1.8rem, 3.6vw, 2.6rem); letter-spacing: -0.02em; }}
    .sub {{ margin: 0; color: #475569; max-width: 65ch; }}
    .controls {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }}
    .search {{ padding: 8px 14px; border-radius: 8px; border: 1px solid #cbd5e1; background: #fff; font: inherit; min-width: 210px; }}
    .filters {{ display: flex; gap: 8px; }}
    .fbtn {{ padding: 8px 14px; border-radius: 8px; border: 1px solid #cbd5e1; background: #fff; cursor: pointer; font-weight: 600; }}
    .fbtn[aria-pressed="true"] {{ background: #0f172a; color: #fff; border-color: #0f172a; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 20px; }}
    .hub-card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 16px rgba(15,23,42,0.05); display: flex; flex-direction: column; }}
    .hub-swatch {{ padding: 22px; display: flex; flex-direction: column; gap: 6px; position: relative; }}
    .hub-num {{ font-family: ui-monospace, monospace; font-size: 0.78rem; opacity: 0.75; }}
    .hub-body {{ padding: 18px 22px 22px; display: flex; flex-direction: column; gap: 16px; flex: 1; justify-content: space-between; }}
    .hub-desc {{ margin: 0; color: #475569; font-size: 0.92rem; }}
    .hub-links {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .hub-btn {{ text-align: center; text-decoration: none; padding: 8px 6px; border-radius: 8px; border: 1px solid #cbd5e1; color: #0f172a; font-size: 0.82rem; font-weight: 600; transition: background 0.15s ease; }}
    .hub-btn:hover {{ background: #f1f5f9; }}
    .hub-btn.primary {{ background: #0f172a; color: #fff; border-color: #0f172a; }}
    .hub-btn.primary:hover {{ background: #1e293b; }}
  </style>
</head>
<body>
  <main class="wrap">
    <header>
      <div>
        <h1>Website Templates Gallery ({total})</h1>
        <p class="sub">{total} complete, standalone 4-page website templates ({total * 4} interactive pages: Home, Dashboard, Login, Cards) crafted for <strong>Button Evolution</strong> — with all 100 Evolution buttons integrated.</p>
      </div>
      <div class="controls">
        <input class="search" id="hub-search" type="search" placeholder="Search styles or industries..." aria-label="Search templates">
        <div class="filters" role="group" aria-label="Filter by mode">
          <button class="fbtn" type="button" data-m="all" aria-pressed="true">All ({total})</button>
          <button class="fbtn" type="button" data-m="light" aria-pressed="false">Light ({light_cnt})</button>
          <button class="fbtn" type="button" data-m="dark" aria-pressed="false">Dark ({dark_cnt})</button>
        </div>
      </div>
    </header>
    <section class="grid" id="hub-grid">
      {"".join(cards)}
    </section>
  </main>
  <script>
    const btns = document.querySelectorAll('.fbtn');
    const cards = document.querySelectorAll('.hub-card');
    const search = document.getElementById('hub-search');
    let mode = 'all';
    function applyFilter() {{
      const q = (search.value || '').trim().toLowerCase();
      cards.forEach(c => {{
        const okMode = (mode === 'all' || c.dataset.mode === mode);
        const okText = (!q || c.textContent.toLowerCase().includes(q));
        c.style.display = (okMode && okText) ? '' : 'none';
      }});
    }}
    btns.forEach(b => b.addEventListener('click', () => {{
      mode = b.dataset.m;
      btns.forEach(x => x.setAttribute('aria-pressed', String(x === b)));
      applyFilter();
    }}));
    search.addEventListener('input', applyFilter);
  </script>
</body>
</html>
"""
    (TEMPLATES_DIR / "index.html").write_text(hub_html, encoding="utf-8")


def main():
    catalog = load_catalog()
    all_templates = TEMPLATES_PART1 + TEMPLATES_PART2 + TEMPLATES_PART3 + TEMPLATES_PART4
    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    for tpl in all_templates:
        build_template(tpl, catalog)
        print(f"Built template: templates/{tpl['slug']}/ (4 pages + CSS/JS/config)")
    build_hub(all_templates)
    print(f"Built master hub: templates/index.html ({len(all_templates)} templates)")


if __name__ == "__main__":
    main()
