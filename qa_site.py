# -*- coding: utf-8 -*-
"""使用 Edge/Playwright 对官网做三档视口巡检和关键页截图。"""
import os
import json
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = r"C:\Users\赵保路\Doubao\chats\2026-12-11\new-chat\官网验收截图-20261214"
os.makedirs(OUT, exist_ok=True)
BASE = "http://127.0.0.1:8137/"
WIDTHS = [1440, 768, 390]
KEY = ["index.html", "features.html", "screenshots.html", "download.html", "guide.html", "articles.html", "article-01.html", "about.html", "sitemap.html", "404.html"]

pages = []
for name in sorted(os.listdir(ROOT)):
    if name.endswith(".html"):
        pages.append(name)

summary = []
with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel="msedge")
    for width in WIDTHS:
        context = browser.new_context(viewport={"width": width, "height": 900}, device_scale_factor=1)
        page = context.new_page()
        for name in pages:
            errors = []
            failed = []
            page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
            page.on("pageerror", lambda exc: errors.append(str(exc)))
            page.on("requestfailed", lambda req: failed.append(req.url))
            url = BASE + name
            page.goto(url, wait_until="load", timeout=25000)
            page.wait_for_timeout(500)
            page.evaluate("""async () => {
                await new Promise(resolve => {
                    let y = 0;
                    const timer = setInterval(() => {
                        window.scrollBy(0, 500);
                        y += 500;
                        if (y >= document.body.scrollHeight) { clearInterval(timer); resolve(); }
                    }, 35);
                });
            }""")
            page.wait_for_timeout(700)
            try:
                page.wait_for_function("Array.from(document.images).every(img => img.complete && img.naturalWidth > 0)", timeout=20000)
            except Exception:
                pass
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(300)
            metrics = page.evaluate("""() => ({
                scrollWidth: document.documentElement.scrollWidth,
                clientWidth: document.documentElement.clientWidth,
                overflow: document.documentElement.scrollWidth > window.innerWidth,
                brokenImages: Array.from(document.images).filter(img => !img.complete || img.naturalWidth === 0).map(img => img.currentSrc || img.src)
            })""")
            item = {"page": name, "width": width, **metrics, "errors": errors[:5], "failed": failed[:5]}
            summary.append(item)
            if name in KEY:
                shot = os.path.join(OUT, f"{width}-{name.replace('.html','')}.png")
                page.screenshot(path=shot, full_page=True)
        context.close()
    browser.close()

bad = [x for x in summary if x["overflow"] or x["errors"] or x["failed"] or x["brokenImages"]]
print("checked:", len(summary))
print("bad:", len(bad))
for x in bad[:30]:
    print(json.dumps(x, ensure_ascii=False))
with open(os.path.join(OUT, "qa-summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)
raise SystemExit(1 if bad else 0)
