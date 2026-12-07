"""Render docs/*.md to themed HTML pages that match index.html.
Usage:  python3 tools/render_docs.py .      (requires the 'markdown' package)"""
import sys, re, html, markdown
REPO = sys.argv[1] if len(sys.argv) > 1 else "."
e = html.escape
s = open(f"{REPO}/index.html").read()
CSS = re.search(r"<style>(.*?)</style>", s, re.S).group(1)
THEME_HEAD = re.search(r"(<script>\s*// Applied before first paint.*?</script>)", s, re.S).group(1)
THEME_JS = re.search(r"(// ----- Theme toggle.*?\}\)\(\);)", s, re.S).group(1)
FONTS = re.search(r'(<link rel="preconnect" href="https://fonts.googleapis.com" />.*?display=swap"\s*/>)', s, re.S).group(1)
NAV = s[s.index('<nav class="navbar">'):s.index('</nav>') + 6]
DOCS = [("00-overview", "Strategy overview"), ("00-strategy-playbook", "Strategy playbook"),
        ("01-little-dell-summary", "Little Dell — summary"), ("01-little-dell-full", "Little Dell — pre-feasibility site plan"),
        ("02-great-salt-lake-summary", "Great Salt Lake — summary"), ("02-great-salt-lake-full", "Great Salt Lake — pre-feasibility site plan"),
        ("03-little-dell-ecological-impact", "Little Dell — ecological impact report"),
        ("04-great-salt-lake-ecological-impact", "Great Salt Lake — ecological impact report"),
        ("05-quantitative-ecological-projections", "Quantitative ecological projections"),
        ("06-little-dell-engineering-tilt-wind-ice", "Little Dell — engineering: tilt, wind and ice"),
        ("07-high-elevation-precedents-and-talking-points", "High-elevation precedents, critiques and talking points"),
        ("08-funding-and-grants", "Funding and grants by site")]
DOC_CSS = """
      .doc { max-width: 900px; margin: 0 auto; padding: 2rem 1.5rem 4rem; }
      .doc__back { display: inline-block; margin-bottom: 1.5rem; font-size: 0.9rem; }
      .doc h1 { font-size: 2.1rem; line-height: 1.2; margin-bottom: 1.2rem; }
      .doc h2 { font-size: 1.55rem; margin: 2.4rem 0 0.8rem; padding-bottom: 0.3rem; border-bottom: 1px solid var(--global-divider-color); }
      .doc h3 { font-size: 1.25rem; margin: 1.8rem 0 0.6rem; }
      .doc h4 { font-size: 1.05rem; margin: 1.4rem 0 0.5rem; color: var(--global-theme-color); }
      .doc p, .doc ul, .doc ol, .doc blockquote, .doc pre { margin-bottom: 1rem; }
      .doc ul, .doc ol { padding-left: 1.6rem; }
      .doc li { margin-bottom: 0.35rem; }
      .doc hr { border: 0; border-top: 1px solid var(--global-divider-color); margin: 2rem 0; }
      .doc blockquote { border-left: 3px solid var(--global-theme-color); padding: 0.4rem 1rem; color: var(--global-text-color-light); }
      .doc pre { overflow-x: auto; padding: 1rem; border-radius: 8px; background: var(--global-code-bg-color); }
      .doc pre code { background: none; padding: 0; }
      .doc img { max-width: 100%; height: auto; border: 1px solid var(--global-divider-color); border-radius: 8px; background: #fff; margin: 0.5rem 0 1.2rem; }
      .doc table { width: 100%; border-collapse: collapse; margin: 1rem 0 1.6rem; font-size: 0.9rem; display: block; overflow-x: auto; }
      .doc th, .doc td { padding: 0.5rem 0.65rem; border-bottom: 1px solid var(--global-divider-color); text-align: left; vertical-align: top; }
      .doc th { font-weight: 600; border-bottom-width: 2px; }
      .doc a { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 2px; }
      .doc__nav { margin-top: 3rem; padding-top: 1rem; border-top: 1px solid var(--global-divider-color); font-size: 0.9rem; }
"""
def link_md_to_html(t): return re.sub(r'(href="(?:docs/)?)([0-9][0-9]-[a-z0-9-]+)\.md"', r'\1\2.html"', t)
for slug, title in DOCS:
    md = open(f"{REPO}/docs/{slug}.md").read()
    md = re.sub(r"`docs/([0-9][0-9]-[a-z0-9-]+)\.md`", r"[\1](\1.html)", md)
    md = re.sub(r"`analysis/([a-z_]+\.(?:R|csv|py|json))`", r"[analysis/\1](../analysis/\1)", md)
    md = re.sub(r"`assets/([a-z0-9-]+\.svg)`", r"[assets/\1](../assets/\1)", md)
    body = link_md_to_html(markdown.markdown(md, extensions=["tables", "fenced_code", "sane_lists"]))
    others = " · ".join(f'<a href="{d}.html">{e(t)}</a>' for d, t in DOCS if d != slug)
    page = f"""<!DOCTYPE html>
<html lang="en" data-theme="light" data-theme-setting="system">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{e(title)} — Multifunction Solar on Utah's Public Waters</title>
    {FONTS}
    {THEME_HEAD}
    <style>{CSS}{DOC_CSS}    </style>
  </head>
  <body>
    {NAV}
    <main class="doc">
      <a class="doc__back" href="../index.html">&larr; Back to the site</a>
{body}
      <p class="doc__nav"><strong>Other documents:</strong> {others}<br />
      <a href="{slug}.md">View markdown source</a></p>
    </main>
    <footer class="site-footer">
      <p>Class 5 pre-feasibility documentation · Multifunction Solar on Utah's Public Waters and Working Lands</p>
    </footer>
    <script>
      {THEME_JS}
    </script>
  </body>
</html>
"""
    open(f"{REPO}/docs/{slug}.html", "w").write(page)
print("rendered", len(DOCS), "doc pages")
