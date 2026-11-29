 # ♿ Keyboard-Only & Screen-Reader A11y Auditor (Zero-LLM)

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge&logo=python)
![Playwright](https://img.shields.io/badge/Playwright-Async-2EAD33?style=for-the-badge&logo=playwright)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.5-009688?style=for-the-badge&logo=fastapi)
![Pytest](https://img.shields.io/badge/Pytest-Governance-0A9EDC?style=for-the-badge&logo=pytest)
![WCAG 2.1 AA](https://img.shields.io/badge/WCAG-2.1_AA_Auditor-success?style=for-the-badge)

A **deterministic, zero-LLM Web Accessibility (A11y) & Governance Auditor** built with **Python, Async Playwright, FastAPI, and Pytest**. Designed to audit web applications for **Keyboard-Only navigation** and **Screen-Reader semantics** without recurring LLM API costs or latency.

---

## 🎯 Why This Project Matters
Most UI tests only verify mouse clicks. However, users who rely on **keyboards** or **screen readers** face critical blockers when developers use non-semantic `<div>` buttons, hide `:focus` outlines, omit `alt` attributes, or create accidental keyboard traps. This engine automates **WCAG 2.1 AA** compliance checks inside CI/CD pipelines.

---

## 🔍 Core Audit Capabilities (5 Deterministic Checks)

1. **`KEYBOARD_TRAP` Detection:** Simulates sequential `Tab` key navigation to detect if focus gets infinitely locked inside a form field, modal, or custom widget.
2. **`INVISIBLE_FOCUS_RING` Audit:** Inspects computed CSS styles (`outlineStyle`, `outlineWidth`, `boxShadow`) on active elements to ensure keyboard users can visually track their cursor.
3. **`MISSING_ALT_TEXT` Audit:** Scans all `<img>` tags to ensure descriptive `alt` attributes exist for screen-reader voice synthesis and fallback rendering.
4. **`UNLABELED_INPUT` Audit:** Verifies that every `<input>`, `<select>`, and `<textarea>` is properly bound to an explicit `<label for="...">`, `aria-label`, or `aria-labelledby`.
5. **`NON_SEMANTIC_CONTROL` Audit:** Flags clickable `<div>` or `<span>` elements (`onclick`) that lack `role="button"` and `tabindex="0"`.

---

## 🏗️ Project Architecture

```text
keyboard-screenreader-auditor/
├── app/
│   └── main.py              # FastAPI target app (/broken-a11y vs /accessible-a11y)
├── auditor/
│   └── a11y_engine.py       # Zero-LLM Playwright DOM & Keyboard Tab-sequence auditor
├── tests/
│   └── test_a11y_audit.py   # Pytest governance suite certifying violations & compliance
├── assets/                  # Execution proof screenshots & HTML governance report
├── .gitattributes           # Excludes generated HTML reports from language stats
├── .gitignore               # Ignores virtual environments, caches & local video files
├── demo_showcase.py         # Visual split-screen live demo runner
├── pytest.ini
├── README.md
└── requirements.txt
```

## 🚀 Quick Start & Execution

### 1. Clone & Setup Environment

```
git clone https://github.com/satyanarayana51115/keyboard-screenreader-auditor.git
cd keyboard-screenreader-auditor
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

```

### 2. Run Pytest A11y Governance Suite

```
pytest -v -s --html=assets/A11Y_AUDIT_REPORT.html --self-contained-html

```
### 3. Run Live Visual Split-Screen Demo

```
python demo_showcase.py

```
---

## 📊 Audit Execution Proof

* **Broken Checkout (`/broken-a11y`):** Caught all **5 WCAG violations** (`KEYBOARD_TRAP`, `INVISIBLE_FOCUS_RING`, `MISSING_ALT_TEXT`, `UNLABELED_INPUT`, `NON_SEMANTIC_CONTROL`).
* **Compliant Checkout (`/accessible-a11y`):** Certified **0 violations** with clean sequential Tab navigation (`promo-input` → `email-input` → `BUTTON`).

### 💻 Terminal Pytest Governance Execution
![Terminal A11y Audit](assets/terminal_a11y_audit.png)

### 📄 Self-Contained HTML Governance Report
![HTML A11y Report](assets/a11y_audit_html_report.png)

---

## 👨‍💻 Author

​Manepalli Satyanarayana — Automation & SDET Engineer

🔗 Portfolio: https://satyanarayana51115.github.io/satya-automation-portfolio/

🔗 GitHub: https://github.com/satyanarayana51115
