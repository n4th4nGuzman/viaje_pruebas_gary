#!/usr/bin/env python3
"""
build.py — Convierte viaje-europa-septiembre-2026.md en un index.html
autocontenido con el tema Pastel (CSS inline + fuentes de Google Fonts).

Uso:
    python build.py

Salida:
    index.html  (listo para commitear y servir desde GitHub Pages)
"""

import re
import markdown
from markdown.extensions.toc import TocExtension

MD_FILE  = "viaje-europa-septiembre-2026.md"
OUT_FILE = "index.html"

# ── CSS del tema Pastel (igual al tema MPE, adaptado para web) ────────────
PASTEL_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400;1,700&family=Lexend:wght@300;400;500;600;700&display=swap');

*, *::before, *::after { box-sizing: border-box; }

:root {
  --p-lavender:   #C5B5E0;
  --p-peach:      #F2BFA8;
  --p-mint:       #9FD4C0;
  --p-sky:        #9FCEE8;
  --p-rose:       #EEB0C2;
  --p-gold:       #F5D890;
  --p-sage:       #B8D8A4;

  --p-lavender-d: #5A4888;
  --p-peach-d:    #884030;
  --p-mint-d:     #286E58;
  --p-sky-d:      #286080;
  --p-rose-d:     #782848;
  --p-gold-d:     #785500;
  --p-sage-d:     #385A28;

  --p-bg:         #FFFCF7;
  --p-white:      #FFFFFF;
  --p-text:       #352A24;
  --p-text-soft:  #6B5A52;
  --p-border:     #E0D4C8;
  --p-border-s:   #EDE4DC;
  --p-shadow:     rgba(80,50,30,.09);
  --p-code-bg:    #F5F0E8;

  --font-body: 'Atkinson Hyperlegible', 'Segoe UI', Arial, sans-serif;
  --font-head: 'Lexend', 'Segoe UI', Arial, sans-serif;
  --font-mono: 'Cascadia Code', 'Consolas', monospace;
}

/* ── Reset y base ─────────────────────────────────────────── */
html { scroll-behavior: smooth; }

body {
  margin: 0;
  padding: 0;
  background: var(--p-bg);
  color: var(--p-text);
  font-family: var(--font-body);
  font-size: 16px;
  line-height: 1.90;
  letter-spacing: .025em;
  word-spacing: .07em;
}

/* ── Header ───────────────────────────────────────────────── */
header {
  background: linear-gradient(120deg, var(--p-lavender-d) 0%, #8270B8 40%, #5A4888 100%);
  color: var(--p-white);
  padding: 1.4rem 2rem 1rem;
  font-family: var(--font-head);
  border-bottom: 4px solid transparent;
  border-image: linear-gradient(90deg,
    var(--p-lavender) 0%, var(--p-peach) 20%, var(--p-gold) 40%,
    var(--p-mint) 60%, var(--p-sky) 80%, var(--p-rose) 100%) 1;
}

header h1 { margin: 0; font-size: 1.5rem; font-weight: 600; letter-spacing: .03em; }
header p  { margin: .2rem 0 0; font-size: .9rem; opacity: .85; }

/* ── Layout: TOC + contenido ─────────────────────────────── */
.page-wrap {
  display: flex;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 1rem;
  gap: 2rem;
  align-items: flex-start;
}

/* ── TOC lateral ──────────────────────────────────────────── */
nav.toc-nav {
  flex: 0 0 240px;
  position: sticky;
  top: 1.5rem;
  max-height: calc(100vh - 3rem);
  overflow-y: auto;
  background: #F5F0FF;
  border-left: 3px solid var(--p-lavender);
  border-radius: 0 10px 10px 0;
  padding: .8rem 1rem;
  font-size: .82rem;
  line-height: 1.6;
  box-shadow: 0 2px 10px var(--p-shadow);
  margin-top: 1.5rem;
}

nav.toc-nav p          { margin: 0 0 .4rem; font-weight: 700; font-family: var(--font-head); color: var(--p-lavender-d); font-size: .9rem; }
nav.toc-nav ul         { margin: 0; padding-left: 1em; list-style: none; }
nav.toc-nav li         { margin: .18rem 0; }
nav.toc-nav a          { color: var(--p-sky-d); text-decoration: none; border-bottom: 1px solid transparent; }
nav.toc-nav a:hover    { color: var(--p-lavender-d); border-bottom-color: var(--p-lavender); }

/* ── Contenido principal ──────────────────────────────────── */
article {
  flex: 1 1 0;
  min-width: 0;
  padding: 1.5rem 0 3rem;
}

/* ── H1 ───────────────────────────────────────────────────── */
article h1 {
  font-family: var(--font-head);
  font-size: 2.1rem;
  font-weight: 700;
  color: var(--p-lavender-d);
  border-bottom: 3px solid var(--p-lavender);
  padding-bottom: .4rem;
  line-height: 1.25;
  letter-spacing: .01em;
}

/* ── H2 — 6 colores rotativos ────────────────────────────── */
article h2 {
  font-family: var(--font-head);
  font-size: 1.3rem;
  font-weight: 600;
  color: var(--p-white);
  background: linear-gradient(90deg, var(--p-lavender-d) 0%, #8270B8 100%);
  border-left: 5px solid var(--p-lavender);
  padding: .6rem 1rem .6rem .9rem;
  margin: 2rem -0.5rem 1rem;
  border-radius: 0 8px 8px 0;
  letter-spacing: .02em;
}
article h2:nth-of-type(6n+2) { background: linear-gradient(90deg,#7A4035,#B87060); border-left-color:var(--p-peach); }
article h2:nth-of-type(6n+3) { background: linear-gradient(90deg,var(--p-mint-d),#4A9878); border-left-color:var(--p-mint); }
article h2:nth-of-type(6n+4) { background: linear-gradient(90deg,var(--p-sky-d),#4A8AAA); border-left-color:var(--p-sky); }
article h2:nth-of-type(6n+5) { background: linear-gradient(90deg,var(--p-rose-d),#A85878); border-left-color:var(--p-rose); }
article h2:nth-of-type(6n+6) { background: linear-gradient(90deg,var(--p-sage-d),#587845); border-left-color:var(--p-sage); }

/* ── H3 — 4 colores rotativos ────────────────────────────── */
article h3 {
  font-family: var(--font-head);
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--p-lavender-d);
  border-left: 3px solid var(--p-lavender);
  padding: 2px 0 2px 10px;
  margin: 1.6rem 0 .5rem;
}
article h3:nth-of-type(4n+2) { color:var(--p-peach-d); border-left-color:var(--p-peach); }
article h3:nth-of-type(4n+3) { color:var(--p-mint-d);  border-left-color:var(--p-mint);  }
article h3:nth-of-type(4n+4) { color:var(--p-sky-d);   border-left-color:var(--p-sky);   }

/* ── H4 ───────────────────────────────────────────────────── */
article h4 {
  font-family: var(--font-head);
  font-size: 1rem;
  font-weight: 600;
  color: var(--p-peach-d);
  border-bottom: 1.5px dashed var(--p-peach);
  padding-bottom: 3px;
  letter-spacing: .03em;
}

/* ── Párrafos / texto ─────────────────────────────────────── */
article p   { margin-bottom: .75rem; text-align: left; hyphens: none; }
article strong { color: var(--p-peach-d); font-weight: 700; }
article em     { color: var(--p-text-soft); font-style: italic; }

/* ── Links ────────────────────────────────────────────────── */
article a {
  color: var(--p-sky-d);
  text-decoration: none;
  border-bottom: 1.5px solid var(--p-sky);
  font-weight: 500;
  padding-bottom: 1px;
}
article a:hover { color: var(--p-lavender-d); border-bottom-color: var(--p-lavender); }

/* ── Listas ───────────────────────────────────────────────── */
article ul, article ol { padding-left: 1.5em; margin-bottom: .75rem; }
article li { margin-bottom: .3em; line-height: 1.9; }
article ul > li::marker { color: var(--p-lavender-d); }
article ol > li::marker { color: var(--p-sky-d); font-weight: 600; }

/* ── Task list ────────────────────────────────────────────── */
article ul.task-list        { list-style: none; padding-left: .3em; }
article li.task-list-item   { list-style: none; margin-left: -1em; }
article input[type=checkbox]{ accent-color: var(--p-mint-d); width:15px; height:15px; margin-right:8px; vertical-align:middle; }

/* ── Tablas ───────────────────────────────────────────────── */
article table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  font-size: .91rem;
  margin: .9rem 0 1.4rem;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 12px var(--p-shadow);
  border: 1px solid var(--p-border);
}
article thead th {
  background: linear-gradient(90deg, var(--p-lavender-d) 0%, #8270B8 100%);
  color: var(--p-white);
  padding: 10px 14px;
  font-family: var(--font-head);
  font-weight: 600;
  font-size: .85rem;
  letter-spacing: .04em;
  text-align: left;
}
article tbody td {
  padding: 9px 14px;
  border-bottom: 1px solid var(--p-border-s);
  vertical-align: top;
  line-height: 1.75;
}
article tbody tr:last-child td   { border-bottom: none; }
article tbody tr:nth-child(even) td { background: #FAF5FF; }
article tbody tr:nth-child(odd)  td { background: var(--p-white); }
article tbody tr:hover td        { background: #FFF0FA; }

/* ── Blockquote ───────────────────────────────────────────── */
article blockquote {
  border-left: 4px solid var(--p-gold);
  background: linear-gradient(100deg, #FFFBE8, #FFFFF8);
  color: var(--p-gold-d);
  padding: .75rem 1.1rem;
  margin: 1rem 0;
  border-radius: 0 10px 10px 0;
  font-size: .97rem;
  box-shadow: 0 1px 6px var(--p-shadow);
}
article blockquote p:last-child { margin-bottom: 0; }

/* ── HR ───────────────────────────────────────────────────── */
article hr {
  border: none;
  height: 3px;
  background: linear-gradient(90deg,
    transparent 0%, var(--p-lavender) 18%, var(--p-peach) 36%,
    var(--p-gold) 52%, var(--p-mint) 68%, var(--p-sky) 84%, transparent 100%);
  margin: 2rem 0;
  opacity: .75;
  border-radius: 2px;
}

/* ── Código ───────────────────────────────────────────────── */
article code {
  font-family: var(--font-mono);
  font-size: .87rem;
  background: var(--p-code-bg);
  color: var(--p-mint-d);
  border: 1px solid var(--p-border);
  border-radius: 5px;
  padding: 2px 6px;
}
article pre {
  background: #2D2620;
  color: #EDE4DC;
  padding: .9rem 1.1rem;
  border-radius: 10px;
  overflow-x: auto;
  border-left: 4px solid var(--p-mint);
  font-size: .87rem;
  line-height: 1.55;
}
article pre code { background:none; border:none; color:inherit; padding:0; }

/* ── Footer ───────────────────────────────────────────────── */
footer {
  background: linear-gradient(120deg, var(--p-lavender-d), #8270B8);
  color: rgba(255,255,255,.85);
  text-align: center;
  padding: 1.2rem;
  font-size: .82rem;
  font-family: var(--font-head);
  border-top: 4px solid transparent;
  border-image: linear-gradient(90deg,
    var(--p-lavender) 0%, var(--p-peach) 20%, var(--p-gold) 40%,
    var(--p-mint) 60%, var(--p-sky) 80%, var(--p-rose) 100%) 1;
}

/* ── Scrollbar ────────────────────────────────────────────── */
::-webkit-scrollbar       { width:6px; height:6px; }
::-webkit-scrollbar-track { background:var(--p-bg); }
::-webkit-scrollbar-thumb { background:var(--p-lavender); border-radius:3px; }

/* ── Responsive ───────────────────────────────────────────── */
@media (max-width: 768px) {
  .page-wrap    { flex-direction: column; padding: 0 .75rem; }
  nav.toc-nav   { position:static; flex:none; width:100%; margin-top:.5rem; max-height:none; }
  article h2    { margin-left: -.75rem; margin-right: -.75rem; }
  article h1    { font-size: 1.6rem; }
}
"""

# ── Plantilla HTML ─────────────────────────────────────────────────────────
HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Itinerario de viaje Europa — Jonathan &amp; Alejandra, Septiembre 2026">
  <title>✈️ Viaje Europa — Septiembre 2026</title>
  <style>{css}</style>
</head>
<body>

<header>
  <h1>✈️ Viaje Europa — Septiembre 2026</h1>
  <p>Jonathan &amp; Alejandra · Francia · Italia · Portugal · 21 días</p>
</header>

<div class="page-wrap">
  <nav class="toc-nav">
    <p>📍 Índice</p>
    {toc}
  </nav>
  <article>
    {content}
  </article>
</div>

<footer>
  ✈️ Jonathan &amp; Alejandra · Septiembre 2026 · Francia · Italia · Portugal
</footer>

</body>
</html>
"""

def build():
    with open(MD_FILE, encoding="utf-8") as f:
        source = f.read()

    md = markdown.Markdown(
        extensions=[
            TocExtension(toc_depth="2-3", title=""),
            "tables",
            "fenced_code",
            "attr_list",
            "def_list",
            "footnotes",
            "md_in_html",
            "pymdownx.tasklist",
            "pymdownx.highlight",
            "pymdownx.inlinehilite",
            "pymdownx.superfences",
            "pymdownx.caret",
            "pymdownx.mark",
            "pymdownx.tilde",
            "pymdownx.critic",
        ],
        extension_configs={
            "pymdownx.tasklist": {"custom_checkbox": True},
            "pymdownx.highlight": {"use_pygments": True},
        },
    )

    content = md.convert(source)
    toc     = md.toc  # generado por TocExtension

    html = HTML_TEMPLATE.format(
        css=PASTEL_CSS,
        toc=toc,
        content=content,
    )

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅  {OUT_FILE} generado correctamente.")


if __name__ == "__main__":
    build()
