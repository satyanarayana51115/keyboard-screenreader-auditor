from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Accessibility Audit Target App")

BASE_STYLE = """
<style>
  body {
    font-family: 'Segoe UI', Arial, sans-serif;
    background-color: #0f172a;
    color: #f8fafc;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    margin: 0;
  }
  .card {
    background: #1e293b;
    padding: 32px;
    border-radius: 16px;
    width: 460px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    border: 2px solid #334155;
  }
  h1 { font-size: 24px; margin-top: 0; }
  .badge-broken { background: #dc2626; padding: 6px 12px; border-radius: 6px; font-size: 14px; font-weight: bold; }
  .badge-pass { background: #16a34a; padding: 6px 12px; border-radius: 6px; font-size: 14px; font-weight: bold; }
  .field { margin: 18px 0; }
  label { display: block; font-size: 16px; margin-bottom: 6px; color: #cbd5e1; }
  input {
    width: 100%;
    padding: 12px;
    font-size: 16px;
    border-radius: 8px;
    border: 2px solid #475569;
    background: #0f172a;
    color: white;
    box-sizing: border-box;
  }
  .btn {
    width: 100%;
    padding: 14px;
    font-size: 18px;
    font-weight: bold;
    border-radius: 8px;
    border: none;
    cursor: pointer;
    margin-top: 10px;
  }
</style>
"""


@app.get("/broken-a11y", response_class=HTMLResponse)
async def broken_a11y():
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Broken A11y Page</title>{BASE_STYLE}
    <style>
      .card {{ border-color: #ef4444; }}
      /* Deliberate Violation: Invisible focus ring */
      input:focus, button:focus {{ outline: none !important; box-shadow: none !important; }}
      .fake-btn {{ background: #ef4444; color: white; text-align: center; }}
    </style>
    </head>
    <body>
      <div class="card">
        <span class="badge-broken">❌ BROKEN PAGE (WCAG FAIL)</span>
        <h1 style="margin-top:14px;">Checkout Form</h1>
        
        <!-- Violation: Missing alt text -->
        <img src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 24 24' fill='%23ff5252'><path d='M12 2L4 5v6.09c0 5.05 3.41 9.76 8 10.91 4.59-1.15 8-5.86 8-10.91V5l-8-3z'/></svg>" id="brand-logo" style="vertical-align: middle; margin-right: 8px;">
        <!-- Violations: Unlabeled inputs + Keyboard Trap -->
        <div class="field">
          <input id="trap-input" type="text" placeholder="Trap Input (Locked Here!)"
                 onkeydown="if(event.key==='Tab'){{event.preventDefault(); this.focus();}}">
        </div>
        <div class="field">
          <input id="unlabeled-email" type="email" placeholder="Email (No Label)">
        </div>
        
        <!-- Violation: Non-semantic clickable div -->
        <div class="btn fake-btn" onclick="alert('Clicked')">Pay Now (Div Button)</div>
      </div>
    </body>
    </html>
    """


@app.get("/accessible-a11y", response_class=HTMLResponse)
async def accessible_a11y():
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head><title>Accessible A11y Page</title>{BASE_STYLE}
    <style>
      .card {{ border-color: #22c55e; }}
      /* High-contrast visible focus ring for keyboard users */
      input:focus, button:focus {{
        outline: 4px solid #facc15 !important;
        outline-offset: 3px;
        background: #1e293b;
      }}
      .real-btn {{ background: #22c55e; color: #052e16; }}
    </style>
    </head>
    <body>
      <div class="card">
        <span class="badge-pass">✅ COMPLIANT PAGE (WCAG 2.1 AA)</span>
        <h1 style="margin-top:14px;">Checkout Form</h1>
        
        <img src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 24 24' fill='%2300e676'><path d='M12 2L4 5v6.09c0 5.05 3.41 9.76 8 10.91 4.59-1.15 8-5.86 8-10.91V5l-8-3zm-1.06 13.54L7.4 12l1.41-1.41 2.12 2.12 4.24-4.24 1.41 1.41-5.64 5.66z'/></svg>" id="brand-logo" alt="Secure Checkout Badge" style="vertical-align: middle; margin-right: 8px;">
        
        <div class="field">
          <label for="promo-input">Promo Code</label>
          <input id="promo-input" type="text" placeholder="Enter promo code">
        </div>
        <div class="field">
          <label for="email-input">Email Address</label>
          <input id="email-input" type="email" placeholder="you@example.com">
        </div>
        
        <button id="submit-btn" class="btn real-btn" type="submit">Complete Checkout</button>
      </div>
    </body>
    </html>
    """