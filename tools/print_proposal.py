"""Print the video proposal from the built guide, with links back to the public site."""

from pathlib import Path
import subprocess

from playwright.sync_api import sync_playwright

guide = Path(__file__).resolve().parents[1] / "docs" / "post-it-follow-up.html"

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    page = browser.new_page()
    page.goto(guide.as_uri())
    page.evaluate("""() => {
        const base = document.querySelector('link[rel=canonical]').href;
        for (const a of document.links) a.href = new URL(a.getAttribute("href"), base);
    }""")
    pdf = page.pdf(prefer_css_page_size=True, print_background=True, tagged=True)
    browser.close()

info = subprocess.check_output(["pdfinfo", "-"], input=pdf).decode()
if not any(line.split() == ["Pages:", "2"] for line in info.splitlines()):
    raise SystemExit("Check the print layout. The proposal and script need a page each.")
guide.with_suffix(".pdf").write_bytes(pdf)
