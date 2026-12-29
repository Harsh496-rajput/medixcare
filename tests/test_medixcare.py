"""Browser regression tests for appointment scheduling.

From the repository root, run
    python -m pip install pytest playwright
    python -m playwright install chromium
    python -m pytest -q tests/test_medixcare.py
"""

import json
import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    # Use an isolated origin and storage for each test. No development server required.
    app = Path(__file__).resolve().parents[1] / "index.html"
    page = browser.new_page(viewport={"width": 1150, "height": 850})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("https://app.test/", lambda route: route.fulfill(path=app))
    page.goto("https://app.test/")
    yield page
    page.close()
    assert not errors, errors


def add(p, a, b, c, status):
    for i, v in enumerate((a, b, c)):
        p.fill("#f" + str(i), v)
    p.select_option("#status", status)
    p.click("#form button")
    assert p.input_value("#f0") == ""


def read(p, sel):
    return p.locator(sel).all_text_contents()


def test_chronology_with_moves_and_date_search(page):
    p = page
    add(p, "Later", "2027-02-03T16:30", "A", "Scheduled")
    add(p, "Earlier", "2027-01-03T18:00", "B", "Scheduled")
    add(p, "Morning", "2027-01-03T08:00", "A", "Scheduled")
    assert read(p, ".item strong") == ["Morning", "Earlier", "Later"]
    assert "2027-01-03 08:00" in read(p, ".item p")[0]
    p.locator(".item select").first.select_option("Completed")
    p.reload()
    assert read(p, ".item strong") == ["Earlier", "Later", "Morning"]
    p.fill("#search", "2027-01")
    assert read(p, ".item strong") == ["Earlier", "Morning"]
    assert "16:30" in p.evaluate("localStorage.getItem('medixcare-v1')")


def test_display_order_does_not_reorder_saved_appointments(page):
    add(page, "Second", "2027-04-02T20:10", "Demo", "Scheduled")
    add(page, "First", "2027-04-01T09:20", "Demo", "Scheduled")
    assert read(page, ".item strong") == ["First", "Second"]
    with page.expect_download() as export:
        page.click("#export")
    rows = json.loads(export.value.path().read_text(encoding="utf-8"))
    assert [r["fields"][0] for r in rows] == ["Second", "First"]
    assert rows[1]["fields"][1] == "2027-04-01T09:20"


def test_reschedule_resorts_only_scheduled_entries(page):
    add(page, "A", "2027-05-02T11:00", "Demo", "Scheduled")
    add(page, "B", "2027-05-03T09:00", "Demo", "Scheduled")
    page.get_by_role("button", name="Reschedule for B").click()
    page.fill(".item input", "2027-05-01T09:30")
    page.click(".item form button:not([type=button])")
    page.reload()
    assert read(page, ".item strong") == ["B", "A"]
    page.locator(".item select").first.select_option("Completed")
    assert page.get_by_role("button", name="Reschedule for B").count() == 0
    assert page.get_by_role("button", name="Reschedule for A").count() == 1
