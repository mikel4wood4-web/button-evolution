#!/usr/bin/env python3
"""Automated headless Chromium QA + clean preview capture for all 30 Arabic RTL templates (240 checks)."""

import functools
import http.server
import json
import socketserver
import sys
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
AR_DIR = ROOT / "templates-ar"
REPORTS_DIR = ROOT / "reports"
PREVIEWS_DIR = ROOT / "previews" / "templates-ar"

SLUGS = sorted(p.name for p in AR_DIR.iterdir() if p.is_dir() and p.name[:2].isdigit())
PAGES = ["index.html", "dashboard.html", "login.html", "cards.html"]
VIEWPORTS = [
    ("desktop", {"width": 1280, "height": 760}),
    ("mobile", {"width": 390, "height": 844}),
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server():
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, port


def run_ar_interactive_checks(page, page_name):
    checks = {}
    checks["is_rtl"] = page.evaluate("document.documentElement.dir") == "rtl"
    checks["is_ar"] = page.evaluate("document.documentElement.lang") == "ar"

    if page_name == "index.html":
        before = page.locator("#estimated-price").inner_text()
        page.click("#bill-yearly")
        after = page.locator("#estimated-price").inner_text()
        checks["estimator_works"] = before != after
    elif page_name == "dashboard.html":
        kpi_7d = page.locator(".kpi-card").first.locator(".kpi-value").inner_text()
        page.click("#range-30d")
        kpi_30d = page.locator(".kpi-card").first.locator(".kpi-value").inner_text()
        checks["range_works"] = kpi_7d != kpi_30d

        total_rows = page.locator("#dash-tbody tr").count()
        page.select_option("#dash-status-filter", "مراجعة")
        vis = page.evaluate("Array.from(document.querySelectorAll('#dash-tbody tr')).filter(r => r.style.display !== 'none').length")
        page.select_option("#dash-status-filter", "all")
        checks["filter_works"] = 0 < vis < total_rows

        page.click("#open-new-entry-btn")
        page.fill("#entry-name", "سجل اختبار عربي")
        page.fill("#entry-owner", "يزن")
        page.fill("#entry-metric", "100%")
        page.click("#submit-new-entry-btn")
        checks["modal_add_works"] = page.locator("#dash-tbody tr").count() == total_rows + 1
    elif page_name == "login.html":
        page.click("#auth-submit-btn")
        checks["validation_error"] = page.locator("#auth-message.error").is_visible()
        page.click("#demo-fill-btn")
        page.click("#toggle-pw-btn")
        checks["pw_toggle"] = page.locator("#auth-password").get_attribute("type") == "text"
        page.click("#auth-submit-btn")
        checks["login_success"] = page.locator("#auth-message.success").is_visible()
        page.click("#tab-signup")
        checks["signup_tab"] = page.locator("#name-field").is_visible()
    elif page_name == "cards.html":
        all_c = page.locator(".interactive-card").count()
        page.click('.card-filter-btn[data-filter="team"]')
        team_c = page.evaluate("Array.from(document.querySelectorAll('.interactive-card')).filter(c => c.style.display !== 'none').length")
        page.click('.card-filter-btn[data-filter="all"]')
        checks["card_filter"] = 0 < team_c < all_c
        page.locator(".fav-btn").first.click()
        checks["bookmark"] = page.locator("#saved-count-num").inner_text() == "1"
        page.locator(".quick-view-btn").first.click()
        checks["quick_view"] = bool(page.evaluate("document.getElementById('card-detail-modal').open"))
        page.click("#close-detail-btn")
        checks["ten_buttons"] = page.locator("#evolution-buttons-grid .btn-stage-card").count() == 10
    return checks


def main():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    httpd, port = start_server()
    base_url = f"http://127.0.0.1:{port}"
    results = {"hub": {}, "templates": {}, "summary": {"total": 0, "passed": 0, "failed": 0}}
    failures = []

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True)

        # Hub check
        ctx = browser.new_context(viewport={"width": 1280, "height": 760})
        page = ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.route("https://fonts.googleapis.com/**", lambda r: r.abort())
        page.route("https://fonts.gstatic.com/**", lambda r: r.abort())
        resp = page.goto(f"{base_url}/templates-ar/index.html", wait_until="load")
        hub_cards = page.locator(".hub-card").count()
        hub_ok = resp.status == 200 and hub_cards == len(SLUGS) and not errs
        results["hub"] = {"status": resp.status, "cards": hub_cards, "errors": errs, "pass": hub_ok}
        if not hub_ok:
            failures.append(f"hub: {results['hub']}")
        ctx.close()

        for slug in SLUGS:
            results["templates"][slug] = {}
            for page_name in PAGES:
                results["templates"][slug][page_name] = {}
                for vp_name, vp_size in VIEWPORTS:
                    ctx = browser.new_context(viewport=vp_size)
                    page = ctx.new_page()
                    errs = []
                    page.on("pageerror", lambda e: errs.append(str(e)))
                    page.route("https://fonts.googleapis.com/**", lambda r: r.abort())
                    page.route("https://fonts.gstatic.com/**", lambda r: r.abort())

                    resp = page.goto(f"{base_url}/templates-ar/{slug}/{page_name}", wait_until="load")
                    page.wait_for_timeout(80)

                    # Capture clean hero screenshot BEFORE any interactions
                    if vp_name == "desktop" and page_name == "index.html":
                        page.screenshot(path=str(PREVIEWS_DIR / f"{slug}.png"), full_page=False)

                    h1_cnt = page.locator("h1").count()
                    overflow = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 1")
                    interactive = run_ar_interactive_checks(page, page_name) if vp_name == "desktop" else {}
                    ok = resp.status == 200 and h1_cnt == 1 and not overflow and not errs and all(interactive.values())
                    rec = {"status": resp.status, "h1": h1_cnt, "overflow": overflow, "errors": errs, "interactive": interactive, "pass": ok}
                    results["templates"][slug][page_name][vp_name] = rec
                    results["summary"]["total"] += 1
                    if ok:
                        results["summary"]["passed"] += 1
                    else:
                        results["summary"]["failed"] += 1
                        failures.append(f"{slug}/{page_name} ({vp_name}): {rec}")
                    ctx.close()
            print(f"Verified Arabic {slug}: 4 pages x 2 viewports")
        browser.close()
    httpd.shutdown()

    (REPORTS_DIR / "arabic-templates-qa.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = [
        "# تقرير اختبارات القوالب العربية الـ 30 (RTL)",
        "",
        f"- **المعرض العربي (`templates-ar/index.html`)**: {'PASS' if results['hub']['pass'] else 'FAIL'} ({results['hub']['cards']} قالباً)",
        f"- **نتيجة الفحوصات**: {results['summary']['passed']} / {results['summary']['total']} ناجح ({results['summary']['failed']} فشل)",
        "- **التغطية**: 30 قالباً عربياً فريداً × 4 صفحات (`index.html`, `dashboard.html`, `login.html`, `cards.html`) × مقاسين (ديسكتوب + موبايل)",
        "",
        "| # | القالب | الرئيسية | لوحة التحكم | الدخول | الكروت |",
        "|---|---|---|---|---|---|",
    ]
    for i, slug in enumerate(SLUGS, 1):
        cells = [
            "PASS" if (results["templates"][slug][p]["desktop"]["pass"] and results["templates"][slug][p]["mobile"]["pass"]) else "FAIL"
            for p in PAGES
        ]
        md.append(f"| {i:02d} | `{slug}` | {' | '.join(cells)} |")
    (REPORTS_DIR / "ARABIC-TEMPLATES-QA.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print(f"\nARABIC QA SUMMARY: {results['summary']['passed']}/{results['summary']['total']} passed, {results['summary']['failed']} failed.")
    if failures:
        for f in failures:
            print(" -", f)
        sys.exit(1)


if __name__ == "__main__":
    main()
