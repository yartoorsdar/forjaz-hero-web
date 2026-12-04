#!/usr/bin/env python3
"""Añade o actualiza un informe de «Avances» en la web.

Uso (desde la raíz del repositorio):

    python tools/add_report.py --src RUTA/index.html --slug noche-27 \
        --short "Noche del 27" --title "Noche del 27 de noviembre" \
        --date "27 nov 2026 · noche" --order 2026-11-27T22 \
        --status cerrado --summary "Una frase para la tarjeta."

`--src` es el index.html del informe (o la carpeta que lo contiene); las
imágenes se leen de la carpeta `img/` que esté junto a él. El script:

  1. sanea el texto (reglas genéricas + las privadas de tools/privado.py, que no
     se sube a git: rutas de disco, enlaces privados, correos, IPs, costes…),
  2. recomprime las imágenes sin metadatos (EXIF/XMP/ICC) y aplica las
     redacciones de `tools/redactions.json`,
  3. escribe `avances/<slug>/index.html`,
  4. actualiza `avances/reports.json` y regenera `avances/index.html`.

Si el slug ya existe, se sobrescribe (útil para un informe «en curso» que se
va actualizando). Después del script, ejecuta `python tools/audit.py` y, si sale
limpio, haz commit y push: Vercel despliega solo.
"""
import argparse, html, json, os, re, shutil, sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Falta Pillow: pip install pillow")

ROOT = Path(__file__).resolve().parent.parent
AV = ROOT / "avances"
REPORTS = AV / "reports.json"
REDACT = ROOT / "tools" / "redactions.json"

NAV = """<div class="fh-nav"><div class="fh-in">
  <a class="fh-brand" href="/"><img src="/assets/img/icon-192.png?v=2" alt="" width="38" height="38"><span>Forjaz</span></a>
  <button class="fh-burger" aria-expanded="false" aria-controls="menu">MENÚ</button>
  <nav class="fh-links" id="menu" aria-label="Principal">
    <a href="/#juego">El juego</a><a href="/clases/">Clases</a><a href="/#mundo">Mundo</a><a href="/#arena">Arena</a><a href="/#oficios">Oficios y comercio</a><a href="/#descargar">Descargar</a><a href="/#galeria">Galería</a><a href="/avances/"{cur}>Avances</a><a href="/changelog/">Changelog</a>
  </nav>
</div></div>"""

FOOT = """<div class="fh-foot"><div class="fh-in">
  <b>FORJAZ</b>
  <p>Juego en desarrollo. Las capturas y textos son del propio proyecto.<br><a href="/avances/">← Todos los avances</a> · <a href="/">Inicio</a></p>
</div></div>"""

HEAD_EXTRA = """<link rel="icon" href="/assets/img/icon-192.png?v=2" type="image/png">
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/site.css?v=7">"""

# Ajuste para que la barra del sitio ocupe todo el ancho aunque el informe use padding lateral en <body>.
NAV_FIX = """<style>
.fh-nav{margin-left:calc(-1*max(16px,env(safe-area-inset-left,0px)));margin-right:calc(-1*max(16px,env(safe-area-inset-right,0px)))}
.fh-nav .fh-in,.fh-foot .fh-in{max-width:1120px;margin:0 auto;padding:0 18px}
.fh-nav .fh-in{display:flex;align-items:center;gap:14px;height:100%}
.fh-foot{margin-left:calc(-1*max(16px,env(safe-area-inset-left,0px)));margin-right:calc(-1*max(16px,env(safe-area-inset-right,0px)));margin-top:3rem}
body{background-image:none}
[hidden]:not([hidden=until-found i]){display:none!important}
img{max-width:100%}
</style>"""

# ---------------------------------------------------------------- saneado de texto
try:  # reglas privadas (archivo fuera de git); sin él solo se aplican las genéricas
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from privado import WORDS, LINK_PRIVADO, DROP_ELEMENTS, DROP_SECTIONS, DROP_DIV
except ImportError:
    WORDS, LINK_PRIVADO, DROP_ELEMENTS, DROP_SECTIONS, DROP_DIV = [], r"https?://\S+\.invalid/", r"(?!x)x", r"(?!x)x", r"(?!x)x"
# <code> que revelan estructura interna del proyecto: se eliminan.
CODE_BAD = re.compile(
    r"[/\\]|\.(py|cs|md|txt|json|asset|unity|prefab|bat|ps1|asmdef|meta)\b|^(IC|TI|SK|SM|PF|AC|TD|DF|TB|TE|MA|FX|UF)_|^git\b|^\[FH|FH_|Tests?$|Service$|Rules\b|^[A-Za-z]+\.[A-Za-z]+$|<.*>")
PATRONES_RUTAS = [
    r"[A-Za-z]:\\[^\s<\"']+", r"/Users/[^\s<\"']+", r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    r"[\w.+-]+@[\w-]+\.[\w.-]+"
]


def clean_text(s: str) -> str:
    for pat, rep in WORDS:
        s = re.sub(pat, rep, s)
    for pat in PATRONES_RUTAS:
        s = re.sub(pat, "", s)
    return s


def sanitize_body(body: str, reports: list) -> str:
    body = re.sub(r"<\!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"<title>.*?</title>|<meta[^>]*>|<link[^>]*>", "", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", "", body, flags=re.S)
    # secciones (y entradas de índice) que casan con DROP_SECTIONS
    def drop_section(m):
        head = re.search(r"<h2[^>]*>(.*?)</h2>", m.group(0), flags=re.S)
        if head and re.search(DROP_SECTIONS, head.group(1), re.I):
            return ""
        return m.group(0)
    body = re.sub(r"<section\b[^>]*>.*?</section>", drop_section, body, flags=re.S)
    body = re.sub(r"<li>(?:(?!</li>).)*?(?:"+DROP_SECTIONS+")(?:(?!</li>).)*?</li>", "", body, flags=re.S)
    # enlaces a artefactos privados: a la página local si es un informe conocido, si no, solo el texto
    def fix_link(m):
        text = m.group(1)
        plain = re.sub(r"<[^>]+>", "", text).strip()
        for r in reports:
            if r.get("short") and r["short"].lower() in plain.lower():
                return f'<a href="/avances/{r["slug"]}/">{text}</a>'
        return text
    body = re.sub(r'<a\s[^>]*href="' + LINK_PRIVADO + r'[^"]*"[^>]*>(.*?)</a>', fix_link, body, flags=re.S)
    # elementos (<p>, <li>) y pies que contienen frases de DROP_ELEMENTS
    body = re.sub(r"<footer\b.*?</footer>", "", body, flags=re.S)
    for tag in ("p", "li"):
        body = re.sub(rf"<{tag}\b[^>]*>(?:(?!</{tag}>).)*?(?:{DROP_ELEMENTS})(?:(?!</{tag}>).)*?</{tag}>", "", body, flags=re.S)
    body = re.sub(r"<div>(?:(?!</div>).)*?(?:" + DROP_DIV + r")(?:(?!</div>).)*?</div>", "", body, flags=re.S)
    # <code> internos
    def fix_code(m):
        inner = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        return "" if CODE_BAD.search(inner) else m.group(0)
    body = re.sub(r"<code>(.*?)</code>", fix_code, body, flags=re.S)
    # los <script> se respetan: «()» y espacios antes de «.» o «;» son código válido
    trozos = re.split(r"(<script.*?</script>)", body, flags=re.S)
    for k in range(0, len(trozos), 2):
        trozos[k] = re.sub(r"\(\s*[,;]?\s*\)", "", trozos[k])
        trozos[k] = re.sub(r"\s+([,.;:])", r"\1", trozos[k])
    body = "".join(trozos)
    # texto visible: aplicar reglas solo fuera de las etiquetas
    parts = re.split(r"(<script.*?</script>|<[^>]+>)", body, flags=re.S)
    for i, p in enumerate(parts):
        if i % 2 == 0:
            parts[i] = clean_text(p)
        elif p.startswith("<") and not p.startswith("<script") and re.search(r'\b(alt|title|aria-label)="', p):
            parts[i] = re.sub(r'(\b(?:alt|title|aria-label)=")([^"]*)(")', lambda m: m.group(1) + clean_text(m.group(2)) + m.group(3), p)
        elif p.startswith("<script"):
            parts[i] = p.replace("-06:00", "+00:00")
    body = "".join(parts)
    body = body.replace("-06:00", "+00:00")
    body = re.sub(r"[ \t]{2,}", " ", body)
    return body


# ---------------------------------------------------------------- imágenes
def load_redactions():
    return json.loads(REDACT.read_text(encoding="utf8")) if REDACT.exists() else {}


def process_image(src: Path, dst: Path, redactions: dict, maxw=1600):
    """Reescribe la imagen solo con píxeles (sin EXIF/XMP/ICC) y aplica redacciones."""
    im = Image.open(src)
    im.load()
    im = im.convert("RGB")
    for box in redactions.get(src.name, []):
        x0, y0, x1, y1 = box["box"]
        if "copy_from" in box:
            sx, sy = box["copy_from"]
            patch = im.crop((sx, sy, sx + (x1 - x0), sy + (y1 - y0)))
        else:
            patch = Image.new("RGB", (x1 - x0, y1 - y0), tuple(box.get("fill", [20, 18, 16])))
        im.paste(patch, (x0, y0))
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    clean = Image.new("RGB", im.size)
    clean.paste(im)
    clean.save(dst, "JPEG", quality=82, optimize=True, progressive=True)  # sin exif= → sin metadatos


# ---------------------------------------------------------------- índice
def cover_url(r):
    c = r["cover"]
    return c if c.startswith("/") else f'/avances/{r["slug"]}/{c}'


def card(r):
    est = "curso" if r["status"] == "curso" else "ok"
    lab = "en curso" if est == "curso" else "cerrado"
    chips = "".join(f"<span>{html.escape(c)}</span>" for c in r.get("chips", []))
    return (f'<a class="card" href="/avances/{r["slug"]}/"><div class="im" style="background-image:url({cover_url(r)})">'
            f'<span class="status {est}">{lab}</span></div><div class="tx"><span class="date">{html.escape(r["date"])}</span>'
            f'<h3>{html.escape(r["title"])}</h3><p>{html.escape(r["summary"])}</p><div class="sum">{chips}</div></div></a>')


def rebuild_index(reports):
    cards = "\n".join(card(r) for r in sorted(reports, key=lambda r: r["order"], reverse=True))
    page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Avances · Forjaz</title>
<meta name="description" content="Informes de avance de Forjaz: lo hecho, lo verificado y lo pendiente tras cada sesión de trabajo, con capturas reales.">
<meta name="theme-color" content="#110e0b">
{HEAD_EXTRA}
</head><body>
{NAV.format(cur=' aria-current="page"')}
<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Avances</div>
  <h1>Cuaderno de forja</h1>
  <p>Tras cada sesión de trabajo se publica un informe: qué se hizo, qué se verificó y qué queda pendiente, con capturas reales del juego en desarrollo.</p>
</div></header>
<main class="wrap" style="padding-top:34px"><div class="news">
{cards}
</div></main>
<footer class="fh-foot"><div class="wrap"><b>FORJAZ</b><p>Juego en desarrollo.</p></div></footer>
<script src="/assets/js/site.js" defer></script>
</body></html>
"""
    (AV / "index.html").write_text(page, encoding="utf8")


# ---------------------------------------------------------------- principal
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", help="index.html del informe o carpeta que lo contiene")
    ap.add_argument("--slug"); ap.add_argument("--short", help="nombre corto para enlaces entre informes")
    ap.add_argument("--title"); ap.add_argument("--date"); ap.add_argument("--order", help="clave de orden, p. ej. 2026-11-27T22")
    ap.add_argument("--status", choices=["cerrado", "curso"], default="cerrado")
    ap.add_argument("--summary"); ap.add_argument("--cover", help="portada: ruta dentro de img/ o ruta del sitio que empiece por /")
    ap.add_argument("--rebuild", action="store_true", help="solo regenerar avances/index.html")
    a = ap.parse_args()

    AV.mkdir(exist_ok=True)
    reports = json.loads(REPORTS.read_text(encoding="utf8")) if REPORTS.exists() else []
    if a.rebuild:
        rebuild_index(reports); print("Índice regenerado."); return
    for need in ("src", "slug", "title", "date", "order", "summary"):
        if not getattr(a, need):
            ap.error(f"falta --{need}")

    src = Path(a.src)
    src_dir = src if src.is_dir() else src.parent
    src_html = src / "index.html" if src.is_dir() else src
    raw = src_html.read_text(encoding="utf8", errors="replace")

    # estilos del informe (se descarta el primero, que es el envoltorio del visor original)
    styles = re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S)
    css = "\n".join(s for s in styles if "--bg" in s or ".plate" in s)
    css = re.sub(r"@import[^;]+;", "", css)
    body = re.search(r"<body[^>]*>(.*)</body>", raw, flags=re.S)
    body = body.group(1) if body else raw
    body = sanitize_body(body, [r for r in reports if r["slug"] != a.slug])

    # imágenes
    out = AV / a.slug
    if out.exists():
        shutil.rmtree(out)
    (out / "img").mkdir(parents=True)
    red = load_redactions()
    used = sorted(set(re.findall(r'src="(img/[^"]+)"', body)))
    for rel in used:
        s = src_dir / rel
        if not s.exists():
            print("  ! falta", rel); continue
        process_image(s, out / rel, red)
    cover = a.cover or (used[0] if used else "")
    if not cover:
        ap.error("el informe no tiene imágenes y no se indicó --cover")

    chips = []  # reservado: etiquetas cortas para la tarjeta (se rellenan a mano en reports.json si se quiere)

    page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Avances · Forjaz</title>
<meta name="description" content="Informes de avance de Forjaz: lo hecho, lo verificado y lo pendiente tras cada sesión de trabajo, con capturas reales.">
<meta name="theme-color" content="#110e0b">
{HEAD_EXTRA}
</head><body>
{NAV.format(cur=' aria-current="page"')}
<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Avances</div>
  <h1>Cuaderno de forja</h1>
  <p>Tras cada sesión de trabajo se publica un informe: qué se hizo, qué se verificó y qué queda pendiente, con capturas reales del juego en desarrollo.</p>
</div></header>
<main class="wrap" style="padding-top:34px"><div class="news">
{cards}
</div></main>
<footer class="fh-foot"><div class="wrap"><b>FORJAZ</b><p>Juego en desarrollo.</p></div></footer>
<script src="/assets/js/site.js" defer></script>
</body></html>
"""
    (AV / "index.html").write_text(page, encoding="utf8")


# ---------------------------------------------------------------- principal
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", help="index.html del informe o carpeta que lo contiene")
    ap.add_argument("--slug"); ap.add_argument("--short", help="nombre corto para enlaces entre informes")
    ap.add_argument("--title"); ap.add_argument("--date"); ap.add_argument("--order", help="clave de orden, p. ej. 2026-11-27T22")
    ap.add_argument("--status", choices=["cerrado", "curso"], default="cerrado")
    ap.add_argument("--summary"); ap.add_argument("--cover", help="portada: ruta dentro de img/ o ruta del sitio que empiece por /")
    ap.add_argument("--rebuild", action="store_true", help="solo regenerar avances/index.html")
    a = ap.parse_args()

    AV.mkdir(exist_ok=True)
    reports = json.loads(REPORTS.read_text(encoding="utf8")) if REPORTS.exists() else []
    if a.rebuild:
        rebuild_index(reports); print("Índice regenerado."); return
    for need in ("src", "slug", "title", "date", "order", "summary"):
        if not getattr(a, need):
            ap.error(f"falta --{need}")

    src = Path(a.src)
    src_dir = src if src.is_dir() else src.parent
    src_html = src / "index.html" if src.is_dir() else src
    raw = src_html.read_text(encoding="utf8", errors="replace")

    # estilos del informe (se descarta el primero, que es el envoltorio del visor original)
    styles = re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S)
    css = "\n".join(s for s in styles if "--bg" in s or ".plate" in s)
    css = re.sub(r"@import[^;]+;", "", css)
    body = re.search(r"<body[^>]*>(.*)</body>", raw, flags=re.S)
    body = body.group(1) if body else raw
    body = sanitize_body(body, [r for r in reports if r["slug"] != a.slug])

    # imágenes
    out = AV / a.slug
    if out.exists():
        shutil.rmtree(out)
    (out / "img").mkdir(parents=True)
    red = load_redactions()
    used = sorted(set(re.findall(r'src="(img/[^"]+)"', body)))
    for rel in used:
        s = src_dir / rel
        if not s.exists():
            print("  ! falta", rel); continue
        process_image(s, out / rel, red)
    cover = a.cover or (used[0] if used else "")
    if not cover:
        ap.error("el informe no tiene imágenes y no se indicó --cover")

    chips = []  # etiquetas cortas opcionales para la tarjeta; se pueden escribir a mano en reports.json

    page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(a.title)} · Forjaz</title>
<meta name="description" content="{html.escape(a.summary)}">
<meta name="theme-color" content="#110e0b">
{HEAD_EXTRA}
<style>
{css}
</style>
{NAV_FIX}
</head><body>
{NAV.format(cur=' aria-current="page"')}
{body}
{FOOT}
<script src="/assets/js/site.js" defer></script>
</body></html>
"""
    (out / "index.html").write_text(page, encoding="utf8")

    entry = dict(slug=a.slug, short=a.short or a.title, title=a.title, date=a.date, order=a.order,
                 status=a.status, summary=a.summary, cover=cover, chips=chips)
    reports = [r for r in reports if r["slug"] != a.slug] + [entry]
    REPORTS.write_text(json.dumps(sorted(reports, key=lambda r: r["order"]), ensure_ascii=False, indent=2), encoding="utf8")
    rebuild_index(reports)
    print(f"Informe «{a.slug}» listo: {len(used)} imágenes. Ahora ejecuta: python tools/audit.py")


if __name__ == "__main__":
    main()
