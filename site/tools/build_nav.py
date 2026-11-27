#!/usr/bin/env python3
# OUTDATED - DO NOT RUN. The deployed pages already contain a nav and footer and
# were edited directly (clean URLs, nav: Tokyo 2027 / How It Works / Champions /
# History / News / Fund / Contact). Running this would insert a second nav and
# footer on every page. Kept only for reference.
"""
build_nav.py — WEC site-wide navigation and footer generator
Inserts clean nav + mobile menu after <body> and footer before </body>.

Run after any nav structure change:
    $ cd /mnt/agents/output/wec-site && python3 tools/build_nav.py
"""

import glob, os

def desktop_nav():
    wec2027 = [
        ("National Championship Partners", "contact.html", False),
        ("Become a Sponsor", "tokyo-2027.html#sponsor", False),
        ("Venue & Details", "tokyo-2027.html", False),
        ("The Announcement", "truth.html", False),
    ]
    championship = [
        ("About WEC", "about.html", False),
        ("How Scoring Works", "platform.html#how-it-works", False),
        ("History & Champions", "history.html", False),
        ("Our Vision", "vision.html", False),
    ]
    more = [
        ("FAQ", "faq.html", False),
        ("Contact", "contact.html", False),
        ("The Founder", "founder.html", False),
        ("Contributors", "contributors.html", False),
    ]

    def dropdown(label, items):
        def make_link(text, href, new_tab):
            target = ' target="_blank"' if new_tab else ''
            return f'        <a href="{href}"{target} class="nav-dropdown-link">{text}</a>'
        links = "\n".join(make_link(t, h, n) for t, h, n in items)
        return f"""      <div class="nav-dropdown">
        <a href="{items[0][1]}" class="nav-link">{label} <svg class="nav-chevron" viewBox="0 0 10 6"><path d="M1 1l4 4 4-4" stroke="currentColor" stroke-width="1.5" fill="none"/></svg></a>
        <div class="nav-dropdown-menu">
{links}
        </div>
      </div>"""

    nav_html = f"""<nav class="navbar">
  <div class="wec-container navbar-inner">
    <a href="index.html" class="logo" title="World Espresso Championship">
      <img src="logo-white.png" alt="WEC" class="nav-logo-img">
      <div class="logo-text">
        <span class="logo-title">WORLD ESPRESSO</span>
        <span class="logo-subtitle">CHAMPIONSHIP</span>
      </div>
    </a>
    <div class="nav-desktop">
{dropdown("WEC 2027", wec2027)}
{dropdown("The Championship", championship)}
      <a href="demo.html" class="nav-link nav-link-gold">Live Demo</a>
      <a href="news.html" class="nav-link">News</a>
{dropdown("More", more)}
    </div>
    <div class="nav-actions">
      <a href="contact.html" class="wec-btn wec-btn-primary wec-btn-sm">Partner With Us</a>
    </div>
    <button class="mobile-toggle" onclick="openMenu()" aria-label="Open menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    </button>
  </div>
</nav>
<div id="mobileOverlay" class="mobile-menu-overlay" onclick="closeMenu()"></div>
<div id="mobileMenu" class="mobile-menu">
  <button class="mobile-menu-close" onclick="closeMenu()" aria-label="Close menu">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6L6 18M6 6l12 12"/></svg>
  </button>
  <a href="contact.html" class="wec-btn wec-btn-primary" style="width:100%;margin-bottom:0.75rem;">Partner With Us</a>
  <a href="demo.html" class="wec-btn wec-btn-secondary" style="width:100%;margin-bottom:1rem;">Live Demo</a>
      <details class="mobile-accordion">
        <summary class="mobile-accordion-title">WEC 2027</summary>
        <div class="mobile-accordion-content">
        <a href="contact.html" class="mobile-menu-link">National Championship Partners</a>
        <a href="tokyo-2027.html#sponsor" class="mobile-menu-link">Become a Sponsor</a>
        <a href="tokyo-2027.html" class="mobile-menu-link">Venue & Details</a>
        <a href="truth.html" class="mobile-menu-link">The Announcement</a>
        </div>
      </details>
      <details class="mobile-accordion">
        <summary class="mobile-accordion-title">The Championship</summary>
        <div class="mobile-accordion-content">
        <a href="about.html" class="mobile-menu-link">About WEC</a>
        <a href="platform.html#how-it-works" class="mobile-menu-link">How Scoring Works</a>
        <a href="history.html" class="mobile-menu-link">History & Champions</a>
        <a href="vision.html" class="mobile-menu-link">Our Vision</a>
        </div>
      </details>
  <a href="news.html" class="mobile-menu-link">News</a>
      <details class="mobile-accordion">
        <summary class="mobile-accordion-title">More</summary>
        <div class="mobile-accordion-content">
        <a href="faq.html" class="mobile-menu-link">FAQ</a>
        <a href="contact.html" class="mobile-menu-link">Contact</a>
        <a href="founder.html" class="mobile-menu-link">The Founder</a>
        <a href="contributors.html" class="mobile-menu-link">Contributors</a>
        </div>
      </details>
  <div style="margin-top:2rem;padding-top:1.5rem;border-top:1px solid var(--border-color);">
    <div style="font-size:0.625rem;font-weight:700;letter-spacing:0.15em;color:var(--cinnamon);margin-bottom:0.75rem;">CONTACT — THE ONLY TWO</div>
    <a href="mailto:tristan@worldespressochampionship.com" style="display:block;font-size:0.875rem;color:var(--text-secondary);margin-bottom:0.5rem;">tristan@worldespressochampionship.com</a>
    <a href="https://wa.me/61449955136" target="_blank" style="display:block;font-size:0.875rem;color:var(--text-secondary);">+61 449 955 136 (WhatsApp)</a>
  </div>
</div>"""
    return nav_html

def footer():
    return f"""<footer class="footer">
  <div class="wec-container" style="padding-top: 3rem; padding-bottom: 2rem;">
    <div class="footer-grid">
      <div>
        <a href="index.html" class="logo" style="margin-bottom: 1rem;">
          <img src="logo-white.png" alt="WEC" style="height: 3rem; width: 3rem;">
          <div class="logo-text">
            <span class="logo-title">WORLD ESPRESSO</span>
            <span class="logo-subtitle">CHAMPIONSHIP</span>
          </div>
        </a>
        <p style="font-size: 0.875rem; max-width: 20rem; margin-bottom: 0.75rem;">The world's most objective espresso competition. Same coffee. Same machine. Only the barista differs.</p>
        <p style="font-size: 0.8125rem; color: var(--text-muted); margin-bottom: 0.25rem;">WEC 2027 World Final — Tokyo, 2 May 2027</p>
        <p style="font-size: 0.8125rem; color: var(--text-muted); margin-bottom: 1rem;">hello@worldespressochampionship.com</p>
        <div class="flex" style="gap: 1rem; margin-bottom: 1.5rem;">
          <a href="https://www.instagram.com/worldespressochampionship" target="_blank" class="social-icon" aria-label="Instagram">
            <svg style="width: 1.25rem; height: 1.25rem;" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>
          </a>
        </div>
        <div style="padding: 1rem; background: rgba(0,0,0,0.2); border-radius: var(--radius-lg); max-width: 20rem;">
          <div style="font-size: 0.625rem; font-weight: 700; letter-spacing: 0.15em; color: var(--cinnamon); margin-bottom: 0.5rem;">CONTACT — THE ONLY TWO</div>
          <a href="mailto:tristan@worldespressochampionship.com" style="font-size: 0.8125rem; color: var(--sand); display: block; margin-bottom: 0.25rem;">tristan@worldespressochampionship.com</a>
          <a href="https://wa.me/61449955136" target="_blank" style="font-size: 0.8125rem; color: var(--sand);">+61 449 955 136 (WhatsApp)</a>
        </div>
      </div>
      <div>
        <h4 style="font-size: 0.75rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: var(--cinnamon); margin-bottom: 1rem;">WEC 2027</h4>
        <ul style="list-style: none; padding: 0; margin: 0;">
          <li style="margin-bottom: 0.5rem;"><a href="contact.html" style="font-size: 0.875rem; color: var(--text-muted);">National Organisers</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="tokyo-2027.html#sponsor" style="font-size: 0.875rem; color: var(--text-muted);">Become a Sponsor</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="tokyo-2027.html" style="font-size: 0.875rem; color: var(--text-muted);">Venue & Details</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="truth.html" style="font-size: 0.875rem; color: var(--text-muted);">The Announcement</a></li>
        </ul>
      </div>
      <div>
        <h4 style="font-size: 0.75rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: var(--cinnamon); margin-bottom: 1rem;">The Championship</h4>
        <ul style="list-style: none; padding: 0; margin: 0;">
          <li style="margin-bottom: 0.5rem;"><a href="about.html" style="font-size: 0.875rem; color: var(--text-muted);">About WEC</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="platform.html#how-it-works" style="font-size: 0.875rem; color: var(--text-muted);">How Scoring Works</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="history.html" style="font-size: 0.875rem; color: var(--text-muted);">History & Champions</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="vision.html" style="font-size: 0.875rem; color: var(--text-muted);">Our Vision</a></li>
        </ul>
      </div>
      <div>
        <h4 style="font-size: 0.75rem; font-weight: 700; letter-spacing: 0.15em; text-transform: uppercase; color: var(--cinnamon); margin-bottom: 1rem;">More</h4>
        <ul style="list-style: none; padding: 0; margin: 0;">
          <li style="margin-bottom: 0.5rem;"><a href="news.html" style="font-size: 0.875rem; color: var(--text-muted);">News</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="faq.html" style="font-size: 0.875rem; color: var(--text-muted);">FAQ</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="contact.html" style="font-size: 0.875rem; color: var(--text-muted);">Contact</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="founder.html" style="font-size: 0.875rem; color: var(--text-muted);">The Founder</a></li>
          <li style="margin-bottom: 0.5rem;"><a href="contributors.html" style="font-size: 0.875rem; color: var(--text-muted);">Contributors</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2026 World Espresso Championship. All rights reserved.</p>
      <div class="footer-bottom-links"><a href="contact.html">Privacy Policy</a><a href="contact.html">Terms of Service</a></div>
    </div>
  </div>
</footer>"""


def apply():
    site_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pages = sorted(glob.glob(os.path.join(site_dir, "*.html")))

    nav_block = desktop_nav()
    foot_block = footer()

    for page in pages:
        with open(page, "r", encoding="utf-8") as f:
            text = f.read()

        # Skip demo.html — it has no nav structure
        if os.path.basename(page) == "demo.html":
            print(f"  — {os.path.basename(page)} (skipped)")
            continue

        # Insert nav + mobile right after <body>
        if "<body>" in text:
            text = text.replace("<body>", "<body>\n" + nav_block + "\n")
        elif "<body " in text:
            # handle <body class="...">
            idx = text.find("<body ")
            end = text.find(">", idx)
            text = text[:end+1] + "\n" + nav_block + "\n" + text[end+1:]
        else:
            print(f"  ✗ {os.path.basename(page)} — no <body> tag found")
            continue

        # Insert footer right before </body>
        if "</body>" in text:
            text = text.replace("</body>", foot_block + "\n</body>")
        else:
            print(f"  ✗ {os.path.basename(page)} — no </body> tag found")
            continue

        with open(page, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"  ✓ {os.path.basename(page)}")


if __name__ == "__main__":
    print("Building WEC navigation…")
    apply()
    print("Done.")
