from playwright.async_api import Page
from typing import Dict, Any, List


async def run_a11y_audit(page: Page, url: str) -> Dict[str, Any]:
    """
    Audits a webpage for Keyboard-Only navigation and Screen-Reader semantics
    using deterministic Playwright DOM & Accessibility tree inspection (Zero-LLM).
    """
    await page.goto(url, wait_until="domcontentloaded")

    violations: List[str] = []
    tab_sequence: List[str] = []

    # 1. Keyboard Navigation & Trap Detection (Simulate 6 Tab presses)
    trap_detected = False
    invisible_focus_count = 0

    for step in range(6):
        await page.keyboard.press("Tab")
        active_info = await page.evaluate("""() => {
            const el = document.activeElement;
            if (!el || el === document.body) return { id: 'BODY', tag: 'BODY', outline: 'none' };
            const style = window.getComputedStyle(el);
            return {
                id: el.id || el.tagName,
                tag: el.tagName,
                outlineStyle: style.outlineStyle,
                outlineWidth: style.outlineWidth,
                boxShadow: style.boxShadow
            };
        }""")

        current_id = active_info["id"]
        tab_sequence.append(current_id)

        # Check if focus ring is suppressed on an interactive element
        if current_id != "BODY":
            has_no_outline = (
                active_info["outlineStyle"] == "none"
                or active_info["outlineWidth"] == "0px"
            )
            has_no_shadow = active_info["boxShadow"] == "none"
            if has_no_outline and has_no_shadow:
                invisible_focus_count += 1

        # Detect if focus stays locked on the exact same non-body element across consecutive Tabs
        if step >= 2 and current_id != "BODY":
            if tab_sequence[-1] == tab_sequence[-2] == tab_sequence[-3]:
                trap_detected = True

    if trap_detected:
        violations.append(f"KEYBOARD_TRAP: Focus locked repeatedly on '{tab_sequence[-1]}'")

    if invisible_focus_count > 0:
        violations.append(
            f"INVISIBLE_FOCUS_RING: {invisible_focus_count} focused state(s) lacked visible outline/box-shadow"
        )

    # 2. Screen-Reader Image Alt-Text Audit
    missing_alt_count = await page.evaluate("""() => {
        const imgs = Array.from(document.querySelectorAll('img'));
        return imgs.filter(img => !img.hasAttribute('alt') || img.getAttribute('alt').trim() === '').length;
    }""")
    if missing_alt_count > 0:
        violations.append(f"MISSING_ALT_TEXT: {missing_alt_count} <img> element(s) missing descriptive alt text")

    # 3. Screen-Reader Form Label Audit
    unlabeled_inputs = await page.evaluate("""() => {
        const inputs = Array.from(document.querySelectorAll('input, select, textarea'));
        return inputs.filter(inp => {
            const id = inp.id;
            const hasExplicitLabel = id && document.querySelector(`label[for="${id}"]`);
            const hasAriaLabel = inp.hasAttribute('aria-label') || inp.hasAttribute('aria-labelledby');
            return !hasExplicitLabel && !hasAriaLabel;
        }).length;
    }""")
    if unlabeled_inputs > 0:
        violations.append(f"UNLABELED_INPUT: {unlabeled_inputs} form field(s) missing <label> or aria-label")

    # 4. Non-Semantic Clickable Div/Span Audit
    inaccessible_buttons = await page.evaluate("""() => {
        const clickables = Array.from(document.querySelectorAll('div[onclick], span[onclick]'));
        return clickables.filter(el => {
            const role = el.getAttribute('role');
            const tabIndex = el.getAttribute('tabindex');
            return role !== 'button' || tabIndex === null;
        }).length;
    }""")
    if inaccessible_buttons > 0:
        violations.append(
            f"NON_SEMANTIC_CONTROL: {inaccessible_buttons} clickable <div>/<span> missing role='button' and tabindex"
        )

    return {
        "url": url,
        "passed": len(violations) == 0,
        "tab_sequence": tab_sequence,
        "violation_count": len(violations),
        "violations": violations,
    }