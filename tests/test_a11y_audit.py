import multiprocessing
import time
import pytest
import uvicorn
from playwright.async_api import async_playwright
from auditor.a11y_engine import run_a11y_audit

BASE_URL = "http://127.0.0.1:8005"


def _run_server():
    uvicorn.run("app.main:app", host="127.0.0.1", port=8005, log_level="error")


@pytest.fixture(scope="module", autouse=True)
def live_server():
    proc = multiprocessing.Process(target=_run_server, daemon=True)
    proc.start()
    time.sleep(1.5)
    yield
    proc.terminate()
    proc.join()


@pytest.mark.asyncio
async def test_detects_keyboard_and_screenreader_violations():
    """Governance check: Auditor must catch traps, invisible focus, missing alt/labels, and fake buttons."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        report = await run_a11y_audit(page, f"{BASE_URL}/broken-a11y")
        await browser.close()

        print("\n[BROKEN PAGE AUDIT REPORT]:", report)
        assert report["passed"] is False
        assert report["violation_count"] == 5
        assert any("KEYBOARD_TRAP" in v for v in report["violations"])
        assert any("INVISIBLE_FOCUS_RING" in v for v in report["violations"])
        assert any("MISSING_ALT_TEXT" in v for v in report["violations"])
        assert any("UNLABELED_INPUT" in v for v in report["violations"])
        assert any("NON_SEMANTIC_CONTROL" in v for v in report["violations"])


@pytest.mark.asyncio
async def test_passes_wcag_compliant_page():
    """Governance check: Auditor must certify a properly structured accessible page with zero violations."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        report = await run_a11y_audit(page, f"{BASE_URL}/accessible-a11y")
        await browser.close()

        print("\n[ACCESSIBLE PAGE AUDIT REPORT]:", report)
        assert report["passed"] is True
        assert report["violation_count"] == 0
        assert report["tab_sequence"][:3] == ["promo-input", "email-input", "BUTTON"]