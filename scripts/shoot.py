#!/usr/bin/env python3
"""Screenshot a URL and frame it in the standard OSSPH highlight layout:
title + subtitle, browser window with URL bar, white OSSPH logo, on solid OSSPH blue.

usage: shoot.py URL OUT.png [--title T] [--subtitle S] [--selector CSS]
                            [--bg COLOR] [--canvas WxH] [--viewport WxH] [--dark]
"""
import argparse
import base64
from html import escape
from pathlib import Path

from playwright.sync_api import sync_playwright

LOGO = Path(__file__).resolve().parent.parent / "assets" / "ossph-logo.png"

p = argparse.ArgumentParser()
p.add_argument("url")
p.add_argument("out")
p.add_argument("--title", default="")
p.add_argument("--subtitle", default="")
p.add_argument("--selector", help="scroll this element to the top before capturing")
p.add_argument("--bg", default="#0060A0")  # OSSPH primary, from ossph.org globals.css
p.add_argument("--canvas", default="1080x1350")
p.add_argument("--viewport", default="1280x1600")  # tall on purpose: the frame crops the bottom
p.add_argument("--dark", action="store_true")
a = p.parse_args()

vw, vh = map(int, a.viewport.split("x"))
cw, ch = map(int, a.canvas.split("x"))
b64 = lambda data: base64.b64encode(data).decode()

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    page = browser.new_page(
        viewport={"width": vw, "height": vh},
        device_scale_factor=2,
        color_scheme="dark" if a.dark else "light",
    )
    page.goto(a.url, wait_until="load", timeout=60_000)
    page.wait_for_timeout(1500)  # ponytail: fixed settle time; wait on a selector if pages render late
    if a.selector:
        # 80px headroom so sticky headers (GitHub's README tab bar) don't cover the top of the element
        page.locator(a.selector).first.evaluate("e => scrollTo(0, e.getBoundingClientRect().top + scrollY - 80)")
        page.wait_for_timeout(500)
    shot = b64(page.screenshot())
    url = page.url.split("://", 1)[-1].rstrip("/")

    frame = browser.new_page(viewport={"width": cw, "height": ch}, device_scale_factor=2)
    frame.set_content(f"""<style>
      html, body {{ margin: 0; height: 100%; }}
      body {{ box-sizing: border-box; padding: 64px 56px 44px; background: {a.bg}; color: #fff;
              font-family: -apple-system, "Segoe UI", Helvetica, Arial, sans-serif;
              display: flex; flex-direction: column; gap: 32px; }}
      h1 {{ margin: 0; font-size: 64px; line-height: 1.1; letter-spacing: -0.02em; }}
      h1:empty, p:empty {{ display: none; }}
      p {{ margin: 12px 0 0; font-size: 28px; line-height: 1.35; opacity: .85;
           display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }}
      .win {{ flex: 1; min-height: 0; display: flex; flex-direction: column; background: #fff;
              border-radius: 14px; overflow: hidden; box-shadow: 0 24px 60px rgba(0,0,0,.35); }}
      .bar {{ display: flex; align-items: center; gap: 8px; padding: 12px 16px;
              background: #e9ecef; border-bottom: 1px solid #d0d7de; }}
      .bar i {{ width: 13px; height: 13px; border-radius: 50%; }}
      .url {{ flex: 1; margin-left: 12px; padding: 5px 14px; border-radius: 8px; background: #fff;
              color: #57606a; font-size: 16px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
      .shot {{ flex: 1; min-height: 0; width: 100%; object-fit: cover; object-position: top; display: block; }}
      .logo {{ height: 52px; align-self: center; filter: brightness(0) invert(1); }}
    </style>
    <div><h1>{escape(a.title)}</h1><p>{escape(a.subtitle)}</p></div>
    <div class="win">
      <div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i>
        <div class="url">{escape(url)}</div></div>
      <img class="shot" src="data:image/png;base64,{shot}">
    </div>
    <img class="logo" src="data:image/png;base64,{b64(LOGO.read_bytes())}">""")
    frame.screenshot(path=a.out)
    browser.close()

print(a.out)
