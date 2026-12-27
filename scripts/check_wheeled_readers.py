"""Smoke-test the running reading room with Python Playwright and Chromium."""
import json
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
base = (sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000").rstrip("/") + "/"
catalog = json.loads((root / "papers.json").read_text(encoding="utf-8"))
papers = {p["review_id"]: p for p in catalog if p.get("review_id")}
assert set(papers) == {f"P{i:02}" for i in [*range(1, 18), 21]}
for key, paper in papers.items():
    local_pdf = root / paper["project"] / "original.pdf"
    allowed = key in {"P03", "P15", "P16", "P21"}
    assert allowed == (paper["status"] == "全文翻译"), key
    assert allowed == local_pdf.exists() == paper["pdf"].startswith("papers/"), key
    assert allowed == (paper["license_url"] == "https://creativecommons.org/licenses/by/4.0/"), key
    assert (paper["status"] == "摘要笔记") == (key in {"P05", "P08", "P11", "P14"}), key

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page()
    for width in (320, 375, 720, 1440):
        page.set_viewport_size({"width": width, "height": 850})
        page.goto(base)
        page.locator(".button").click()
        page.locator('[data-tag="双轮足"]').click()
        assert page.locator(".card").count() == 18
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert page.locator(".method-preview img").evaluate_all(
            """images => images.length === 18 && images.every(img =>
                getComputedStyle(img).objectFit === 'contain' &&
                img.height <= img.parentElement.clientHeight + 1)"""
        )
        for query in ("Gökbakan", "CTBC", "10.1109/LRA.2023.3322084", "P01"):
            page.fill("#search", query)
            assert page.locator(".card").count() == 1, query
        page.locator(".quick-read-button").click()
        assert page.locator(".quick-read-panel").is_visible()
        page.keyboard.press("Escape")
        assert not page.locator(".quick-read-panel").is_visible()
        page.locator(".card-foot a").first.click()
        assert page.url.endswith(papers["P01"]["reader"])
        page.locator('a[href*="index.html"]').click()
        page.locator(".card").first.wait_for()
        assert page.locator(".card").count() == 18
        for key, paper in papers.items():
            if paper["status"] == "全文翻译":
                page.goto(base + "?tag=双轮足#library")
                page.fill("#search", key)
                assert page.locator(".card").count() == 1
                page.locator(".card-foot a").first.click()
                assert page.url.endswith(paper["reader"])
                assert page.locator(".chinese h1").inner_text() == paper["title"]
                assert page.locator("header a").first.get_attribute("href") == "original.pdf"
                assert page.locator(".chinese .credit a").first.get_attribute("href") == paper["source"]
                assert page.evaluate("""[...document.querySelectorAll('nav a')].every(a =>
                    document.getElementById(a.hash.slice(1)))""")
                for selector in (".chinese", ".parallel"):
                    if selector == ".parallel":
                        page.click("#parallelBtn")
                    article = page.locator(selector)
                    assert article.is_visible()
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (key, width)
                    assert article.locator("img").evaluate_all("""async imgs => {
                        await Promise.all(imgs.map(img => {
                            img.loading = 'eager';
                            return img.decode();
                        }));
                        return imgs.every(img => img.naturalWidth > 0 &&
                            img.clientWidth <= img.parentElement.clientWidth + 1);
                    }"""), (key, width)
                    assert article.locator(".equation").count() > 0
                    assert article.locator(".equation").evaluate_all("""els => els.every(el =>
                        el.scrollWidth <= el.clientWidth &&
                        el.getBoundingClientRect().height <= el.firstChild.height + 2)"""), key
                page.click("#zhBtn")
                assert page.locator(".chinese").is_visible()
                continue
            page.goto(base + paper["reader"])
            assert page.locator("h1").inner_text() == paper["title"]
            assert page.locator("figure img").evaluate("img => img.naturalWidth > 0")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), key
            assert page.locator(".math").evaluate(
                """el => el.scrollWidth <= el.clientWidth &&
                   el.nextElementSibling.getBoundingClientRect().top -
                   el.getBoundingClientRect().bottom < 26"""
            ), key
            target = paper["pdf"] or paper["source"]
            if target.startswith("papers/"):
                target = "original.pdf"
            assert page.locator("header a").first.get_attribute("href") == target, key
        print(f"{width}px passed", flush=True)
    page.route("**/papers.json", lambda route: route.abort())
    page.goto(base + "?tag=双轮足#library")
    page.locator(".card").first.wait_for()
    assert page.locator(".card").count() == 18
    assert page.evaluate("embeddedPapers.filter(p => p.review_id)") == list(papers.values())
    print("Embedded catalog passed")
    browser.close()
