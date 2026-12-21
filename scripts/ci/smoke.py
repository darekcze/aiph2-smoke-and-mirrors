#!/usr/bin/env python3
"""Exercise the demo from a local source snapshot in Chromium."""

import argparse
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


DEMO_URL = "https://smoke-and-mirrors.invalid/"
VIEWPORTS = {"desktop": (1440, 900), "mobile": (390, 844)}


def check_viewport(browser, html, viewport):
    width, height = viewport
    context = browser.new_context(
        viewport={"width": width, "height": height}, service_workers="block"
    )
    errors = []
    other_requests = []

    def serve_snapshot(route):
        if route.request.url == DEMO_URL and route.request.method == "GET":
            route.fulfill(body=html, content_type="text/html; charset=utf-8")
        else:
            other_requests.append(route.request.url)
            route.abort()

    try:
        context.route("**/*", serve_snapshot)
        page = context.new_page()
        page.set_default_timeout(6000)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(DEMO_URL)
        expect(page.get_by_role("heading", name="Studio Wzrostu Sprzedawcy")).to_be_visible()

        reason = page.get_by_role("button", name="Dlaczego ta rekomendacja?")
        explanation = page.locator("#explain")
        expect(explanation).to_be_hidden()
        reason.click()
        expect(explanation).to_be_visible()
        reason.click()
        expect(explanation).to_be_hidden()

        feedback = page.locator("#status")
        selected = page.locator("button.selected")
        expect(feedback).to_have_text("Brak odpowiedzi testera.")
        page.get_by_role("button", name="Zrobię to").click()
        expect(feedback).to_contain_text("deklaruje wykonanie")
        expect(selected).to_have_text("Zrobię to")
        page.get_by_role("button", name="Nie ufam").click()
        expect(feedback).to_contain_text("nie ufa rekomendacji")
        expect(selected).to_have_text("Nie ufam")
        if errors or other_requests:
            raise AssertionError(f"Unexpected browser errors or requests: {errors}, {other_requests}")
    finally:
        context.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", type=Path, help="path to a system Chromium executable")
    args = parser.parse_args()
    html = (Path(__file__).resolve().parents[2] / "index.html").read_bytes()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chromium, timeout=15000)
        try:
            for name, viewport in VIEWPORTS.items():
                check_viewport(browser, html, viewport)
                print(f"{name.capitalize()}: explanation and both feedback paths passed.", flush=True)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
