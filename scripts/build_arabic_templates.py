#!/usr/bin/env python3
"""Build all 30 unique native-Arabic RTL 4-page website templates + Arabic master hub."""

import html
import json
import re
from pathlib import Path

from arabic_defs_1 import ARABIC_TEMPLATES_1
from arabic_defs_2 import ARABIC_TEMPLATES_2
from build_templates import (
    build_base_css,
    get_category_buttons,
    load_catalog,
    make_button_with_label,
    render_card_svg,
    render_hero_svg,
)

ROOT = Path(__file__).resolve().parent.parent
AR_DIR = ROOT / "templates-ar"


def expand_kpis(kpis_tuple):
    v1, l1, v2, l2, v3, l3, v4, l4 = kpis_tuple
    return {
        "7d": [
            {"label": l1, "value": v1, "delta": "+12.4%"},
            {"label": l2, "value": v2, "delta": "+8.6%"},
            {"label": l3, "value": v3, "delta": "+5.2%"},
            {"label": l4, "value": v4, "delta": "+14.1%"},
        ],
        "30d": [
            {"label": l1, "value": f"{v1} · 30ي", "delta": "+21.8%"},
            {"label": l2, "value": f"{v2} · 30ي", "delta": "+16.4%"},
            {"label": l3, "value": f"{v3} · 30ي", "delta": "+11.0%"},
            {"label": l4, "value": f"{v4} · 30ي", "delta": "+24.5%"},
        ],
        "90d": [
            {"label": l1, "value": f"{v1} · 90ي", "delta": "+38.2%"},
            {"label": l2, "value": f"{v2} · 90ي", "delta": "+29.7%"},
            {"label": l3, "value": f"{v3} · 90ي", "delta": "+19.5%"},
            {"label": l4, "value": f"{v4} · 90ي", "delta": "+42.0%"},
        ],
    }


def render_ar_head(tpl, title, description):
    return f"""<!doctype html>
<html lang="ar" dir="rtl" data-template="{tpl['slug']}">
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


def render_ar_header(tpl, active):
    pages = [
        ("index.html", "الرئيسية", "home"),
        ("dashboard.html", "لوحة التحكم", "dashboard"),
        ("cards.html", "الكروت والعناصر", "cards"),
        ("login.html", "تسجيل الدخول", "login"),
    ]
    links = []
    for href, label, key in pages:
        cls = "nav-link active" if key == active else "nav-link"
        aria = ' aria-current="page"' if key == active else ""
        links.append(f'<a class="{cls}" href="{href}"{aria}>{label}</a>')
    nav_html = "\n        ".join(links)
    initial = tpl["brand"].strip()[0]
    return f"""  <a class="skip-link" href="#main-content">تخطّي إلى المحتوى الرئيسي</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="index.html">
        <span class="brand-mark" data-config="brand-mark">{html.escape(initial)}</span>
        <span>
          <span class="brand-name" data-config="brand-name">{html.escape(tpl['brand'])}</span>
          <span class="brand-sub" data-config="category-label">{html.escape(tpl['category'])}</span>
        </span>
      </a>
      <nav class="main-nav" id="main-nav" aria-label="التنقل الرئيسي">
        {nav_html}
      </nav>
      <div class="header-actions">
        <button class="icon-btn" id="dir-toggle" type="button" aria-label="تبديل اتجاه الصفحة">LTR</button>
        <a class="btn-outline" href="../index.html">جميع القوالب (30)</a>
        <button class="icon-btn mobile-toggle" id="mobile-menu-btn" type="button" aria-expanded="false" aria-controls="main-nav" aria-label="فتح القائمة">☰</button>
      </div>
    </div>
  </header>"""


def render_ar_footer(tpl):
    return f"""  <footer class="site-footer">
    <div class="container footer-inner">
      <span><strong data-config="brand-name">{html.escape(tpl['brand'])}</strong> · قالب {html.escape(tpl['category'])} العربي</span>
      <span>مبني ضمن Button Evolution بواسطة ZoZoPeak · HTML/CSS/JS خالص</span>
    </div>
  </footer>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>"""


def build_ar_index(tpl, cat_buttons):
    btn_map = {b["id"]: b for b in cat_buttons}
    primary = make_button_with_label(btn_map[tpl["primary_btn"]]["html"], tpl["cta_primary"], 'id="hero-primary-cta" data-nav="dashboard.html"')
    secondary = make_button_with_label(btn_map[tpl["secondary_btn"]]["html"], tpl["cta_secondary"], 'id="hero-secondary-cta" data-nav="cards.html"')
    est_cta = make_button_with_label(btn_map[tpl["cta_btn"]]["html"], "ابدأ التجربة المجانية", 'id="estimator-cta" data-nav="login.html"')

    stats_html = "\n".join(
        f'<div><span class="stat-num">{html.escape(v)}</span><span class="stat-label">{html.escape(l)}</span></div>'
        for v, l in tpl["stats"]
    )
    features_html = "\n".join(
        f"""<article class="card">
          <span class="tag">{html.escape(tag)}</span>
          <h3>{html.escape(title)}</h3>
          <p class="muted">{html.escape(desc)}</p>
        </article>"""
        for title, desc, tag in tpl["features"]
    )

    return f"""{render_ar_head(tpl, f"{tpl['brand']} — قالب {tpl['category']}", tpl['tagline'])}
<body>
{render_ar_header(tpl, "home")}
  <main id="main-content">
    <section class="hero">
      <div class="container hero-grid">
        <div>
          <span class="hero-badge" data-config="hero-eyebrow">{html.escape(tpl['eyebrow'])}</span>
          <h1 data-config="hero-title">{html.escape(tpl['hero_title'])}</h1>
          <p class="lead" data-config="hero-subtitle">{html.escape(tpl['hero_sub'])}</p>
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
            <h2>مصمم بروح {html.escape(tpl['category'])}</h2>
            <p class="muted">قالب عربي متكامل من 4 صفحات تفاعلية: الرئيسية، لوحة التحكم، تسجيل الدخول، والكروت.</p>
          </div>
          <a class="btn-outline" href="cards.html">استعرض جميع الكروت ←</a>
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
            <span class="tag">حاسبة الباقات التفاعلية</span>
            <h2>احسب باقة فريقك بسهولة</h2>
            <p class="muted">حرّك شريط المقاعد واختر دورة الفوترة لمشاهدة التكلفة الشهرية فوراً.</p>
            <div style="margin: 18px 0;">
              <div class="segmented" role="group" aria-label="دورة الفوترة">
                <button class="seg-btn" type="button" id="bill-monthly" data-billing="monthly" aria-pressed="true">شهري</button>
                <button class="seg-btn" type="button" id="bill-yearly" data-billing="yearly" aria-pressed="false">سنوي (خصم 20%)</button>
              </div>
            </div>
            <label for="seat-range"><strong>عدد المقاعد: <span id="seat-count">10</span></strong></label>
            <input class="range-input" id="seat-range" type="range" min="1" max="50" value="10">
          </div>
          <div class="price-box">
            <span class="tag" id="plan-tier-badge">باقة النمو</span>
            <div class="price-big" id="estimated-price">$190</div>
            <p class="muted" id="price-caption">شهرياً · تُفوتر كل شهر</p>
            <div style="margin-top: 16px;">
              {est_cta}
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
{render_ar_footer(tpl)}
</body>
</html>
"""


def build_ar_dashboard(tpl, cat_buttons):
    btn_map = {b["id"]: b for b in cat_buttons}
    add_btn = make_button_with_label(btn_map[tpl["primary_btn"]]["html"], "+ إضافة سجل", 'id="open-new-entry-btn"')
    kpis_all = expand_kpis(tpl["kpis"])
    kpi_cards_html = "\n".join(
        f"""<article class="kpi-card" data-kpi-idx="{i}">
            <div class="kpi-label">{html.escape(k['label'])}</div>
            <div class="kpi-value">{html.escape(k['value'])}</div>
            <div class="kpi-delta">{html.escape(k['delta'])}</div>
          </article>"""
        for i, k in enumerate(kpis_all["7d"])
    )
    days = ["السبت", "الأحد", "الإثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة"]
    series = {"7d": [54, 62, 69, 74, 81, 88, 94], "30d": [46, 56, 64, 71, 79, 86, 93], "90d": [38, 48, 59, 68, 77, 87, 96]}
    bars_html = "\n".join(
        f"""<div class="chart-col">
              <div class="chart-bar" style="height: {val}%;" data-value="{val}" title="{days[i]}: {val}%"></div>
              <span class="chart-day">{days[i]}</span>
            </div>"""
        for i, val in enumerate(series["7d"])
    )
    status_cls = {"نشط": "Active", "مراجعة": "Review", "متوقف": "Paused"}
    rows_html = "\n".join(
        f"""<tr data-status="{html.escape(st)}">
              <td><strong>{html.escape(rid)}</strong></td>
              <td>{html.escape(name)}</td>
              <td>{html.escape(owner)}</td>
              <td><span class="status-pill status-{status_cls.get(st, 'Active')}">{html.escape(st)}</span></td>
              <td>{html.escape(metric)}</td>
              <td class="muted">{html.escape(upd)}</td>
            </tr>"""
        for rid, name, owner, st, metric, upd in tpl["rows"]
    )
    dash_json = json.dumps({"kpis": kpis_all, "chart_series": series}, ensure_ascii=False).replace("</", "<\\/")

    return f"""{render_ar_head(tpl, f"لوحة التحكم — {tpl['brand']}", tpl['dash_sub'])}
<body>
{render_ar_header(tpl, "dashboard")}
  <div class="dash-shell">
    <aside class="sidebar" aria-label="أقسام لوحة التحكم">
      <a class="side-link active" href="dashboard.html">نظرة عامة <span>●</span></a>
      <a class="side-link" href="cards.html">الكروت والعناصر <span>10</span></a>
      <a class="side-link" href="index.html">الصفحة الرئيسية <span>↖</span></a>
      <a class="side-link" href="login.html">تسجيل الدخول <span>🔒</span></a>
    </aside>
    <main class="dash-main" id="main-content">
      <div class="dash-toolbar">
        <div>
          <h1>{html.escape(tpl['dash_title'])}</h1>
          <p class="muted" style="margin:0;">{html.escape(tpl['dash_sub'])}</p>
        </div>
        <div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;">
          <div class="segmented" role="group" aria-label="الفترة الزمنية">
            <button class="seg-btn" type="button" id="range-7d" data-range="7d" aria-pressed="true">7 أيام</button>
            <button class="seg-btn" type="button" id="range-30d" data-range="30d" aria-pressed="false">30 يوماً</button>
            <button class="seg-btn" type="button" id="range-90d" data-range="90d" aria-pressed="false">90 يوماً</button>
          </div>
          {add_btn}
        </div>
      </div>

      <section class="grid-4" id="kpi-grid" aria-label="المؤشرات الرئيسية" style="margin-bottom:20px;">
        {kpi_cards_html}
      </section>

      <section class="panel" style="margin-bottom:20px;">
        <div class="section-head" style="margin-bottom:8px;">
          <div>
            <h2>مؤشر الأداء الأسبوعي</h2>
            <p class="muted" id="chart-readout" style="margin:0;">مرّر المؤشر على أي عمود لعرض تفاصيل اليوم.</p>
          </div>
          <span class="tag" id="active-range-badge">آخر 7 أيام</span>
        </div>
        <div class="chart-wrap" id="dash-chart" aria-label="مخطط الأداء الأسبوعي">
          {bars_html}
        </div>
      </section>

      <section class="panel">
        <div class="dash-toolbar" style="margin-bottom:16px;">
          <h2 style="margin:0;">أحدث السجلات</h2>
          <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
            <label for="dash-search" class="skip-link">بحث في السجلات</label>
            <input class="input" id="dash-search" type="search" placeholder="ابحث بالاسم أو المسؤول..." style="width:220px;">
            <label for="dash-status-filter" class="skip-link">تصفية حسب الحالة</label>
            <select class="select" id="dash-status-filter" style="width:140px;">
              <option value="all">كل الحالات</option>
              <option value="نشط">نشط</option>
              <option value="مراجعة">مراجعة</option>
              <option value="متوقف">متوقف</option>
            </select>
          </div>
        </div>
        <div class="table-wrap">
          <table id="dash-table">
            <thead>
              <tr>
                <th>الرمز</th>
                <th>البند</th>
                <th>المسؤول</th>
                <th>الحالة</th>
                <th>المؤشر</th>
                <th>آخر تحديث</th>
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
      <h2 id="new-entry-title" style="margin:0;">إضافة سجل جديد</h2>
      <button class="icon-btn" type="button" id="close-new-entry-btn" aria-label="إغلاق">✕</button>
    </div>
    <form id="new-entry-form">
      <div class="field">
        <label for="entry-name">اسم البند</label>
        <input class="input" id="entry-name" required placeholder="مثال: إطلاق المرحلة الجديدة">
      </div>
      <div class="field">
        <label for="entry-owner">المسؤول</label>
        <input class="input" id="entry-owner" required placeholder="مثال: سارة العلي">
      </div>
      <div class="field">
        <label for="entry-status">الحالة</label>
        <select class="select" id="entry-status">
          <option value="نشط">نشط</option>
          <option value="مراجعة">مراجعة</option>
          <option value="متوقف">متوقف</option>
        </select>
      </div>
      <div class="field">
        <label for="entry-metric">القيمة أو المؤشر</label>
        <input class="input" id="entry-metric" required placeholder="مثال: 99% أو 4,500$">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:10px;margin-top:18px;">
        <button class="btn-outline" type="button" id="cancel-new-entry-btn">إلغاء</button>
        <button class="btn-solid" type="submit" id="submit-new-entry-btn">حفظ السجل</button>
      </div>
    </form>
  </dialog>

  <script id="dash-data" type="application/json">{dash_json}</script>
{render_ar_footer(tpl)}
</body>
</html>
"""


def build_ar_login(tpl, cat_buttons):
    btn_map = {b["id"]: b for b in cat_buttons}
    submit_btn = make_button_with_label(btn_map[tpl["cta_btn"]]["html"], "تسجيل الدخول للمنصة", 'id="auth-submit-btn"')
    submit_btn = submit_btn.replace('type="button"', 'type="submit"')

    return f"""{render_ar_head(tpl, f"تسجيل الدخول — {tpl['brand']}", f"سجّل الدخول أو أنشئ حسابك في {tpl['brand']}")}
<body>
{render_ar_header(tpl, "login")}
  <main class="auth-shell" id="main-content">
    <section class="auth-showcase">
      <span class="hero-badge">بوابة الدخول — {html.escape(tpl['category'])}</span>
      <h1>أهلاً بك مجدداً في {html.escape(tpl['brand'])}.</h1>
      <p class="lead">{html.escape(tpl['tagline'])}</p>
      <div class="hero-visual" id="login-visual-slot" data-image-slot="login">
        {render_hero_svg(tpl)}
      </div>
      <p class="muted" style="font-size:0.9rem;">«الانتقال إلى نظام {html.escape(tpl['category'])} العربي اختصر نصف وقت إطلاق مشاريعنا.» — فريق التصميم العربي</p>
    </section>

    <section class="auth-form-pane">
      <div class="auth-card">
        <div class="segmented" role="tablist" aria-label="وضع الحساب" style="width:100%;margin-bottom:22px;">
          <button class="seg-btn" type="button" role="tab" id="tab-signin" data-auth-tab="signin" aria-pressed="true" style="flex:1;">تسجيل الدخول</button>
          <button class="seg-btn" type="button" role="tab" id="tab-signup" data-auth-tab="signup" aria-pressed="false" style="flex:1;">إنشاء حساب</button>
        </div>

        <h2 id="auth-heading" style="margin-bottom:6px;">سجّل الدخول إلى حسابك</h2>
        <p class="muted" id="auth-sub" style="margin:0 0 18px;font-size:0.9rem;">أدخل بياناتك أو استخدم زر التعبئة التجريبية السريعة بالأسفل.</p>

        <div class="form-msg" id="auth-message" role="alert"></div>

        <form id="auth-form" novalidate>
          <div class="field" id="name-field" style="display:none;">
            <label for="auth-name">الاسم الكامل</label>
            <input class="input" id="auth-name" type="text" autocomplete="name" placeholder="يزن المنصور">
          </div>
          <div class="field">
            <label for="auth-email">البريد الإلكتروني</label>
            <input class="input" id="auth-email" type="email" autocomplete="email" placeholder="name@company.com" required>
          </div>
          <div class="field">
            <label for="auth-password">كلمة المرور</label>
            <div class="pw-wrap">
              <input class="input" id="auth-password" type="password" autocomplete="current-password" placeholder="6 أحرف على الأقل" required style="padding-inline-end:68px;">
              <button class="pw-toggle" type="button" id="toggle-pw-btn" aria-label="إظهار كلمة المرور">إظهار</button>
            </div>
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;font-size:0.86rem;">
            <label style="display:inline-flex;align-items:center;gap:8px;cursor:pointer;">
              <input type="checkbox" id="remember-me" checked> تذكّرني
            </label>
            <button type="button" id="forgot-pw-btn" style="border:none;background:none;color:var(--accent);cursor:pointer;font-weight:600;">نسيت كلمة المرور؟</button>
          </div>
          <div style="display:flex;flex-direction:column;gap:12px;">
            {submit_btn}
            <button class="btn-outline" type="button" id="demo-fill-btn">تعبئة بيانات تجريبية</button>
          </div>
        </form>
      </div>
    </section>
  </main>

  <dialog class="modal" id="forgot-modal" aria-labelledby="forgot-title">
    <div class="modal-head">
      <h2 id="forgot-title" style="margin:0;">استعادة كلمة المرور</h2>
      <button class="icon-btn" type="button" id="close-forgot-btn" aria-label="إغلاق">✕</button>
    </div>
    <p class="muted">أدخل بريدك الإلكتروني وسنرسل لك رابط استعادة آمن فوراً.</p>
    <form id="forgot-form">
      <div class="field">
        <label for="forgot-email">البريد الإلكتروني</label>
        <input class="input" id="forgot-email" type="email" required placeholder="name@company.com">
      </div>
      <div style="display:flex;justify-content:flex-end;gap:10px;">
        <button class="btn-outline" type="button" id="cancel-forgot-btn">إلغاء</button>
        <button class="btn-solid" type="submit">إرسال الرابط</button>
      </div>
    </form>
  </dialog>
{render_ar_footer(tpl)}
</body>
</html>
"""


def build_ar_cards(tpl, cat_buttons):
    cards_parts = []
    for idx, (cat, badge, title, desc, price, meta) in enumerate(tpl["cards"]):
        cards_parts.append(f"""<article class="card interactive-card" data-category="{html.escape(cat)}" data-card-id="c{idx+1}" data-title="{html.escape(title)}" data-desc="{html.escape(desc)}" data-price="{html.escape(price)}" data-meta="{html.escape(meta)}">
          <div class="card-media" data-image-slot="card-{idx + 1}">
            {render_card_svg(tpl, idx)}
          </div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
            <span class="tag" style="margin:0;">{html.escape(badge)}</span>
            <button class="icon-btn fav-btn" type="button" aria-pressed="false" aria-label="حفظ {html.escape(title)}" data-fav-id="c{idx+1}">☆</button>
          </div>
          <h3>{html.escape(title)}</h3>
          <p class="muted" style="font-size:0.92rem;">{html.escape(desc)}</p>
          <div class="card-foot">
            <div>
              <div class="card-price">{html.escape(price)}</div>
              <div class="muted" style="font-size:0.78rem;">{html.escape(meta)}</div>
            </div>
            <button class="btn-outline quick-view-btn" type="button">معاينة سريعة</button>
          </div>
        </article>""")
    cards_grid = "\n".join(cards_parts)

    btn_stages = []
    for b in cat_buttons:
        btn_stages.append(f"""<div class="btn-stage-card">
          <div class="btn-stage-canvas" style="background:{html.escape(b['background'])};" dir="ltr">
            {b['html']}
          </div>
          <div class="btn-stage-meta">
            <strong>#{b['number']:03d} {html.escape(b['name'])}</strong>
            <span class="muted">Evolution</span>
          </div>
        </div>""")
    btn_stages_html = "\n".join(btn_stages)

    return f"""{render_ar_head(tpl, f"الكروت والعناصر — {tpl['brand']}", f"كروت تفاعلية و10 أزرار Evolution لقالب {tpl['brand']}")}
<body>
{render_ar_header(tpl, "cards")}
  <main id="main-content" class="container section">
    <div class="section-head">
      <div>
        <span class="hero-badge">مكتبة كروت {html.escape(tpl['category'])}</span>
        <h1>الكروت التفاعلية وعناصر الواجهة</h1>
        <p class="muted" style="margin:0;">صفّ البطاقات حسب التصنيف، احفظ المفضلة، استعرض التفاصيل، وجرّب أزرار Evolution العشرة الحية.</p>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
        <span class="icon-btn" id="saved-counter" aria-live="polite">★ المحفوظات: <strong id="saved-count-num">0</strong></span>
        <label for="cards-search" class="skip-link">بحث في الكروت</label>
        <input class="input" id="cards-search" type="search" placeholder="ابحث في الكروت..." style="width:200px;">
      </div>
    </div>

    <div class="segmented" role="group" aria-label="تصفية الكروت" style="margin-bottom:24px;flex-wrap:wrap;">
      <button class="seg-btn card-filter-btn" type="button" data-filter="all" aria-pressed="true">الكل (6)</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="featured" aria-pressed="false">مميز</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="metrics" aria-pressed="false">مؤشرات</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="team" aria-pressed="false">الفريق</button>
      <button class="seg-btn card-filter-btn" type="button" data-filter="pricing" aria-pressed="false">الباقات</button>
    </div>

    <section class="grid-3" id="cards-grid" aria-label="معرض الكروت">
      {cards_grid}
    </section>

    <section class="section" style="padding-bottom:0;">
      <div class="section-head">
        <div>
          <h2>أزرار Evolution المدمجة في هذا القالب (10 أزرار)</h2>
          <p class="muted" style="margin:0;">أزرار حية ومستقلة بدون مكتبات خارجية جاهزة للنسخ والاستخدام المباشر.</p>
        </div>
      </div>
      <div class="btn-stage-grid" id="evolution-buttons-grid">
        {btn_stages_html}
      </div>
    </section>
  </main>

  <dialog class="modal" id="card-detail-modal" aria-labelledby="detail-modal-title">
    <div class="modal-head">
      <h2 id="detail-modal-title" style="margin:0;">تفاصيل البطاقة</h2>
      <button class="icon-btn" type="button" id="close-detail-btn" aria-label="إغلاق">✕</button>
    </div>
    <p id="detail-modal-desc" class="muted"></p>
    <div style="display:flex;justify-content:space-between;align-items:center;padding:14px;border-radius:var(--radius-sm);background:var(--surface-2);margin:16px 0;">
      <strong id="detail-modal-price"></strong>
      <span id="detail-modal-meta" class="muted"></span>
    </div>
    <div style="display:flex;justify-content:flex-end;gap:10px;">
      <button class="btn-outline" type="button" id="close-detail-btn-2">إغلاق</button>
      <a class="btn-solid" href="login.html">متابعة</a>
    </div>
  </dialog>
{render_ar_footer(tpl)}
</body>
</html>
"""


AR_APP_JS = r"""/* وحدة التحكم التفاعلية للقوالب العربية + دعم site-config.json */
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

  // 1. تطبيق تخصيصات site-config.json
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
        qsa('[data-config="brand-mark"]').forEach((n) => (n.textContent = cfg.brandName.trim()[0]));
      }
      if (cfg.heroTitle && qs('[data-config="hero-title"]')) qs('[data-config="hero-title"]').textContent = cfg.heroTitle;
      if (cfg.heroSubtitle && qs('[data-config="hero-subtitle"]')) qs('[data-config="hero-subtitle"]').textContent = cfg.heroSubtitle;
      if (cfg.images) {
        Object.entries(cfg.images).forEach(([slot, src]) => {
          if (!src) return;
          const container = qs(`[data-image-slot="${slot}"]`);
          if (container) container.innerHTML = `<img src="${src}" alt="${cfg.brandName || "صورة مخصصة"} ${slot}" loading="lazy">`;
        });
      }
    })
    .catch(() => {});

  // 2. القائمة المتجاوبة وتبديل الاتجاه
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
      showToast(next === "rtl" ? "تم التحويل إلى الاتجاه العربي RTL" : "تم التحويل إلى اتجاه LTR");
    });
  }

  qsa("[data-nav]").forEach((btn) => {
    btn.addEventListener("click", () => {
      window.location.href = btn.getAttribute("data-nav");
    });
  });

  // 3. حاسبة الباقات في الصفحة الرئيسية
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
    priceEl.textContent = `$${seats * unit}`;
    if (captionEl) captionEl.textContent = billingMode === "yearly" ? "شهرياً · تُفوتر سنوياً (توفير 20%)" : "شهرياً · تُفوتر كل شهر";
    if (tierBadge) tierBadge.textContent = seats <= 5 ? "باقة البداية" : seats <= 25 ? "باقة النمو" : "باقة المؤسسات";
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

  // 4. لوحة التحكم
  const dashDataEl = qs("#dash-data");
  if (dashDataEl) {
    const dashData = JSON.parse(dashDataEl.textContent);
    const rangeBtns = qsa("[data-range]");
    const rangeBadge = qs("#active-range-badge");
    const chartReadout = qs("#chart-readout");
    const days = ["السبت", "الأحد", "الإثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة"];
    const rangeNames = { "7d": "آخر 7 أيام", "30d": "آخر 30 يوماً", "90d": "آخر 90 يوماً" };

    qsa(".chart-bar").forEach((bar, i) => {
      bar.addEventListener("mouseenter", () => {
        if (chartReadout) chartReadout.textContent = `مؤشر يوم ${days[i]}: ${bar.dataset.value}% من الهدف`;
      });
    });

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
        if (rangeBadge) rangeBadge.textContent = rangeNames[range] || range;
        showToast(`تم تحديث اللوحة إلى ${rangeNames[range] || range}`);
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
        const match = (!q || row.textContent.toLowerCase().includes(q)) && (st === "all" || row.getAttribute("data-status") === st);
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
    const stMap = { "نشط": "Active", "مراجعة": "Review", "متوقف": "Paused" };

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
        const id = `AR-${Math.floor(100 + Math.random() * 899)}`;
        const tr = document.createElement("tr");
        tr.setAttribute("data-status", status);
        tr.innerHTML = `<td><strong>${id}</strong></td><td>${name}</td><td>${owner}</td><td><span class="status-pill status-${stMap[status] || "Active"}">${status}</span></td><td>${metric}</td><td class="muted">الآن</td>`;
        dashTbody.prepend(tr);
        entryForm.reset();
        modal.close();
        filterTable();
        showToast(`تمت إضافة السجل ${id} بنجاح`);
      });
    }
  }

  // 5. صفحة تسجيل الدخول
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
        if (authHeading) authHeading.textContent = authMode === "signup" ? "أنشئ حسابك الجديد" : "سجّل الدخول إلى حسابك";
        if (submitLabel) submitLabel.textContent = authMode === "signup" ? "إنشاء الحساب" : "تسجيل الدخول للمنصة";
        if (authMsg) { authMsg.className = "form-msg"; authMsg.textContent = ""; }
      });
    });

    if (togglePw && pwInput) {
      togglePw.addEventListener("click", () => {
        const isPw = pwInput.type === "password";
        pwInput.type = isPw ? "text" : "password";
        togglePw.textContent = isPw ? "إخفاء" : "إظهار";
      });
    }

    if (demoBtn) {
      demoBtn.addEventListener("click", () => {
        if (qs("#auth-name")) qs("#auth-name").value = "يزن المنصور";
        qs("#auth-email").value = "yazan@arabic.studio";
        qs("#auth-password").value = "Arab2026!";
        showToast("تمت تعبئة البيانات التجريبية");
      });
    }

    authForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = qs("#auth-email").value.trim();
      const pw = pwInput.value;
      const name = qs("#auth-name") ? qs("#auth-name").value.trim() : "";

      if (authMode === "signup" && name.length < 2) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "الرجاء إدخال الاسم الكامل لإنشاء الحساب.";
        return;
      }
      if (!email || !email.includes("@") || !email.includes(".")) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "الرجاء إدخال بريد إلكتروني صحيح.";
        return;
      }
      if (pw.length < 6) {
        authMsg.className = "form-msg error";
        authMsg.textContent = "يجب أن تتكون كلمة المرور من 6 أحرف على الأقل.";
        return;
      }
      authMsg.className = "form-msg success";
      authMsg.innerHTML =
        authMode === "signup"
          ? `تم إنشاء الحساب لـ <strong>${email}</strong> بنجاح. <a href="dashboard.html" style="text-decoration:underline;">افتح لوحة التحكم ←</a>`
          : `مرحباً بك <strong>${email}</strong>. <a href="dashboard.html" style="text-decoration:underline;">افتح لوحة التحكم ←</a>`;
      showToast(authMode === "signup" ? "تم إنشاء الحساب بنجاح" : "تم تسجيل الدخول بنجاح");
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
        showToast("تم إرسال رابط استعادة كلمة المرور");
      });
    }
  }

  // 6. صفحة الكروت التفاعلية
  const cardsGrid = qs("#cards-grid");
  if (cardsGrid) {
    const slug = document.documentElement.getAttribute("data-template") || "ar-tpl";
    const storageKey = `be_ar_saved_${slug}`;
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
        showToast(saved.has(id) ? "تم الحفظ في المفضلة" : "تمت الإزالة من المفضلة");
      });
    });

    function filterCards() {
      const q = (cardsSearch ? cardsSearch.value : "").trim().toLowerCase();
      qsa(".interactive-card", cardsGrid).forEach((card) => {
        const cat = card.getAttribute("data-category");
        const ok = (activeCat === "all" || cat === activeCat) && (!q || card.textContent.toLowerCase().includes(q));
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


def build_ar_template(tpl, catalog):
    out_dir = AR_DIR / tpl["slug"]
    (out_dir / "styles").mkdir(parents=True, exist_ok=True)
    (out_dir / "scripts").mkdir(parents=True, exist_ok=True)
    (out_dir / "assets" / "images").mkdir(parents=True, exist_ok=True)

    cat_buttons = get_category_buttons(catalog, tpl["button_category"])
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
    (out_dir / "scripts" / "app.js").write_text(AR_APP_JS, encoding="utf-8")

    (out_dir / "index.html").write_text(build_ar_index(tpl, cat_buttons), encoding="utf-8")
    (out_dir / "dashboard.html").write_text(build_ar_dashboard(tpl, cat_buttons), encoding="utf-8")
    (out_dir / "login.html").write_text(build_ar_login(tpl, cat_buttons), encoding="utf-8")
    (out_dir / "cards.html").write_text(build_ar_cards(tpl, cat_buttons), encoding="utf-8")

    site_config = {
        "template": tpl["slug"],
        "category": tpl["category"],
        "categoryEn": tpl["category_en"],
        "brandName": tpl["brand"],
        "dir": "rtl",
        "lang": "ar",
        "heroTitle": tpl["hero_title"],
        "heroSubtitle": tpl["hero_sub"],
        "colors": {"--accent": tpl["tokens"]["--accent"], "--accent-2": tpl["tokens"]["--accent-2"]},
        "images": {"hero": "", "login": "", "card-1": "", "card-2": "", "card-3": "", "card-4": "", "card-5": "", "card-6": ""},
        "includedButtons": [b["id"] for b in cat_buttons],
    }
    (out_dir / "site-config.json").write_text(json.dumps(site_config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out_dir / "assets" / "images" / ".gitkeep").write_text("", encoding="utf-8")
    (out_dir / "README.md").write_text(
        f"# {tpl['brand']} — قالب {tpl['category']} العربي\n\nقالب موقع عربي كامل (RTL) من 4 صفحات تفاعلية (`index.html`, `dashboard.html`, `login.html`, `cards.html`). عدّل `site-config.json` لتغيير الاسم والألوان وإضافة الصور داخل `assets/images/`.\n",
        encoding="utf-8",
    )


def build_ar_hub(all_templates):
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
          <strong style="font-size:1.3rem;">{html.escape(tpl['brand'])}</strong>
          <span style="opacity:0.82;font-size:0.88rem;">{html.escape(tpl['category'])} · {html.escape(tpl['category_en'])}</span>
        </div>
        <div class="hub-body">
          <p class="hub-desc">{html.escape(tpl['tagline'])}</p>
          <div class="hub-links">
            <a class="hub-btn primary" href="{tpl['slug']}/index.html">الرئيسية</a>
            <a class="hub-btn" href="{tpl['slug']}/dashboard.html">اللوحة</a>
            <a class="hub-btn" href="{tpl['slug']}/login.html">الدخول</a>
            <a class="hub-btn" href="{tpl['slug']}/cards.html">الكروت</a>
          </div>
        </div>
      </article>""")

    hub_html = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="30 قالب موقع عربي فريد ومتكامل (120 صفحة تفاعلية RTL)">
  <title>معرض القوالب العربية الفريدة — 30 تصميماً</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;800&display=swap">
  <style>
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: 'Cairo', system-ui, sans-serif; background: #f8fafc; color: #0f172a; line-height: 1.6; }}
    .wrap {{ width: min(1240px, calc(100% - 32px)); margin: 0 auto; padding: 36px 0 64px; }}
    header {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 16px; margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px; }}
    h1 {{ margin: 0 0 8px; font-size: clamp(1.8rem, 3.6vw, 2.6rem); }}
    .sub {{ margin: 0; color: #475569; max-width: 65ch; }}
    .controls {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }}
    .search {{ padding: 8px 14px; border-radius: 8px; border: 1px solid #cbd5e1; background: #fff; font: inherit; min-width: 220px; }}
    .filters {{ display: flex; gap: 8px; }}
    .fbtn {{ padding: 8px 14px; border-radius: 8px; border: 1px solid #cbd5e1; background: #fff; cursor: pointer; font-weight: 700; font-family: inherit; }}
    .fbtn[aria-pressed="true"] {{ background: #0f172a; color: #fff; border-color: #0f172a; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 20px; }}
    .hub-card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 16px; overflow: hidden; box-shadow: 0 4px 16px rgba(15,23,42,0.05); display: flex; flex-direction: column; }}
    .hub-swatch {{ padding: 22px; display: flex; flex-direction: column; gap: 6px; }}
    .hub-num {{ font-family: ui-monospace, monospace; font-size: 0.78rem; opacity: 0.75; }}
    .hub-body {{ padding: 18px 22px 22px; display: flex; flex-direction: column; gap: 16px; flex: 1; justify-content: space-between; }}
    .hub-desc {{ margin: 0; color: #475569; font-size: 0.92rem; }}
    .hub-links {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }}
    .hub-btn {{ text-align: center; text-decoration: none; padding: 8px 4px; border-radius: 8px; border: 1px solid #cbd5e1; color: #0f172a; font-size: 0.82rem; font-weight: 700; transition: background 0.15s ease; }}
    .hub-btn:hover {{ background: #f1f5f9; }}
    .hub-btn.primary {{ background: #0f172a; color: #fff; border-color: #0f172a; }}
  </style>
</head>
<body>
  <main class="wrap">
    <header>
      <div>
        <h1>معرض القوالب العربية الفريدة ({total})</h1>
        <p class="sub">{total} قالب موقع عربي كامل ومستقل بـ RTL أصيل ({total * 4} صفحة تفاعلية: الرئيسية، لوحة التحكم، تسجيل الدخول، والكروت).</p>
      </div>
      <div class="controls">
        <input class="search" id="hub-search" type="search" placeholder="ابحث باسم التصميم أو المجال..." aria-label="بحث في القوالب">
        <div class="filters" role="group" aria-label="تصفية حسب الوضع">
          <button class="fbtn" type="button" data-m="all" aria-pressed="true">الكل ({total})</button>
          <button class="fbtn" type="button" data-m="light" aria-pressed="false">فاتح ({light_cnt})</button>
          <button class="fbtn" type="button" data-m="dark" aria-pressed="false">داكن ({dark_cnt})</button>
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
    (AR_DIR / "index.html").write_text(hub_html, encoding="utf-8")


def main():
    catalog = load_catalog()
    all_ar = ARABIC_TEMPLATES_1 + ARABIC_TEMPLATES_2
    AR_DIR.mkdir(parents=True, exist_ok=True)
    for tpl in all_ar:
        build_ar_template(tpl, catalog)
        print(f"Built Arabic template: templates-ar/{tpl['slug']}/")
    build_ar_hub(all_ar)
    print(f"Built Arabic hub: templates-ar/index.html ({len(all_ar)} templates)")


if __name__ == "__main__":
    main()
