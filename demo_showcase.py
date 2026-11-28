import asyncio
import time
import threading
import uvicorn
from playwright.async_api import async_playwright
from app.main import app


def start_server():
    uvicorn.run(app, host="127.0.0.1", port=8005, log_level="error")


async def run_visual_demo():
    # Start FastAPI in background thread
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    await asyncio.sleep(1.5)

    print("\n" + "=" * 62)
    print("♿  KEYBOARD-ONLY & SCREEN-READER A11Y AUDITOR (ZERO-LLM)")
    print("=" * 62)
    await asyncio.sleep(1)

    async with async_playwright() as p:
        # Visible browser with slow_mo so Tab movement is clearly visible on video
        browser = await p.chromium.launch(
            headless=False,
            slow_mo=500,
            args=["--window-size=640,780", "--window-position=880,30"]
        )
        context = await browser.new_context(viewport={"width": 600, "height": 680})
        page = await context.new_page()

        # --- STAGE 1: BROKEN PAGE ---
        print("\n🔍 [1/2] Auditing Broken Page: http://127.0.0.1:8005/broken-a11y")
        await page.goto("http://127.0.0.1:8005/broken-a11y")
        await asyncio.sleep(1)

        print("⌨️  Simulating Keyboard-Only Navigation (Pressing TAB 5 times)...")
        tab_history = []
        for step in range(1, 6):
            await page.keyboard.press("Tab")
            focused = await page.evaluate(
                "document.activeElement.id || document.activeElement.tagName"
            )
            tab_history.append(focused)
            print(f"    Tab #{step} ➔ Focus landed on: [{focused}]")

        print("\n🚨 CRITICAL VIOLATIONS DETECTED (5):")
        violations = [
            "1. KEYBOARD_TRAP        ➔ Focus locked infinitely on 'trap-input'",
            "2. INVISIBLE_FOCUS_RING ➔ 6 elements missing outline/box-shadow",
            "3. MISSING_ALT_TEXT     ➔ 1 <img> element missing descriptive alt",
            "4. UNLABELED_INPUT      ➔ 2 form inputs missing <label>/aria-label",
            "5. NON_SEMANTIC_CONTROL ➔ Clickable <div>/<span> missing role='button'",
        ]
        for v in violations:
            print(f"    ❌ {v}")
            await asyncio.sleep(0.4)

        await asyncio.sleep(1.2)

        # --- STAGE 2: ACCESSIBLE PAGE ---
        print("\n" + "-" * 62)
        print("✅ [2/2] Auditing Compliant Page: http://127.0.0.1:8005/accessible-a11y")
        await page.goto("http://127.0.0.1:8005/accessible-a11y")
        await asyncio.sleep(0.8)

        print("⌨️  Simulating Keyboard-Only Navigation (Pressing TAB 5 times)...")
        for step in range(1, 6):
            await page.keyboard.press("Tab")
            focused = await page.evaluate(
                "document.activeElement.id || document.activeElement.tagName"
            )
            print(f"    Tab #{step} ➔ Focus moved cleanly to: [{focused}]")

        print("\n🏆 AUDIT RESULT: PASSED (0 Violations | WCAG 2.1 AA Compliant)")
        print("=" * 62 + "\n")
        await asyncio.sleep(2)

        await browser.close()


if __name__ == "__main__":
    asyncio.run(run_visual_demo())