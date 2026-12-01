r"""Genera la página pública «Changelog» (/changelog/) desde las notas de versión del juego.

Uso (desde la raíz del repositorio):
    python tools/add_changelog.py --src <Versiones.md>

Lee el Markdown (secciones «## 0.2.0 · build 14 · 1 dic 2026», aviso «>» opcional y subsecciones
«### Nuevo / Cambios / Correcciones»), sanea el texto con las mismas reglas que add_report.py
(tools/privado.py) y escribe changelog/index.html y changelog/latest.json (lo usa la portada).
Sin dependencias externas. Después: python tools/audit.py
"""
import argparse, html, json, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from add_report import NAV, FOOT, HEAD_EXTRA, clean_text  # mismo menú, pie y saneado que Avances

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "changelog"
DEFAULT_SRC = os.environ.get("FORJAZ_VERSIONES", "")  # o pasar --src

try:
    from privado import AUDIT
except ImportError:
    AUDIT = []
EXTRA_BAD = []

GROUPS = [("nuevo", "Nuevo", "new"), ("cambios", "Cambios", "chg"), ("correcciones", "Corregido", "fix")]
HEAD_RE = re.compile(r"^##\s+(\d+\.\d+\.[\dx]+)\s*·\s*(?:builds?\s+([\d a-z]+?)\s*·\s*)?(.+?)\s*$", re.I)


def inline(s: str) -> str:
    s = clean_text(s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`([^`]*)`", r"\1", s)
    return re.sub(r"\s{2,}", " ", s).strip()


def parse(md: str):
    versions, cur, sub = [], None, None
    body = md.split("\n---\n", 1)[-1] if "\n---\n" in md else md  # ignora «Cómo se numeran…»
    for line in body.splitlines():
        m = HEAD_RE.match(line)
        if m:
            cur = dict(version=m.group(1), build=m.group(2), date=m.group(3), notice=[], intro=[], groups={})
            versions.append(cur); sub = None; continue
        if cur is None or line.strip() in ("", "---"):
            continue
        if line.startswith("### "):
            key = line[4:].strip().lower()
            sub = next((g[0] for g in GROUPS if key.startswith(g[0][:5])), None)
            if sub: cur["groups"][sub] = []
            continue
        if line.startswith(">"):
            cur["notice"].append(line.lstrip("> ").rstrip())
        elif line.startswith("- ") and sub:
            cur["groups"][sub].append(line[2:].strip())
        elif sub is None:
            cur["intro"].append(line.strip())
    return versions


def render(v, first):
    title = f'{v["version"]}'
    meta = f'<span class="fh-cl-build">build {html.escape(v["build"])}</span>' if v["build"] else ""
    h = [f'<article class="fh-cl-ver" id="v{v["version"]}"><header><h2>{html.escape(title)}</h2>{meta}'
         f'<span class="fh-cl-date">{html.escape(v["date"])}</span>'
         + ('<span class="fh-cl-last">última</span>' if first else "") + "</header>"]
    if v["notice"]:
        h.append(f'<p class="fh-cl-notice">{inline(" ".join(v["notice"]))}</p>')
    if v["intro"]:
        h.append(f'<p class="fh-cl-intro">{inline(" ".join(v["intro"]))}</p>')
    for key, label, cls in GROUPS:
        items = v["groups"].get(key)
        if items:
            h.append(f'<h3 class="fh-cl-{cls}">{label}</h3><ul>' + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>")
    h.append("</article>")
    return "\n".join(h)


CSS = """<style>
.fh-cl{max-width:820px;margin:0 auto;padding:34px 18px 10px}
.fh-cl-ver{background:linear-gradient(180deg,#2a241c,#16120e);border:2px solid #000;outline:1px solid var(--gold-lo);box-shadow:0 8px 20px rgba(0,0,0,.6);padding:20px 22px 12px;margin-bottom:22px}
.fh-cl-ver header{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;border-bottom:1px solid var(--stone-3);padding-bottom:10px;margin-bottom:6px}
.fh-cl-ver h2{font-size:1.5rem;letter-spacing:.06em;color:var(--gold-hi);margin:0}
.fh-cl-build,.fh-cl-date,.fh-cl-last{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase}
.fh-cl-build{color:var(--gold)}.fh-cl-date{color:var(--ember)}
.fh-cl-last{color:#7ad07f;border:1px solid #3d6b40;padding:.1rem .45rem;border-radius:2px}
.fh-cl-ver h3{font-family:var(--mono);font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;margin:16px 0 6px;padding-left:10px;border-left:3px solid var(--gold)}
.fh-cl-new{color:#7ad07f;border-color:#7ad07f!important}.fh-cl-chg{color:var(--gold-hi)}.fh-cl-fix{color:var(--ember-hi);border-color:var(--ember)!important}
.fh-cl-ver ul{margin:0 0 6px;padding-left:1.2rem}
.fh-cl-ver li{margin:.28rem 0;font-size:.95rem}
.fh-cl-notice{margin:12px 0 4px;padding:10px 14px;border:1px solid var(--ember);background:rgba(224,102,44,.1);font-size:.93rem}
.fh-cl-intro{color:var(--muted);margin:12px 0}
</style>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--src", default=DEFAULT_SRC, help="Versiones.md del juego (o variable FORJAZ_VERSIONES)")
    
    a = ap.parse_args()
    if not a.src:
        ap.error("falta --src (o la variable FORJAZ_VERSIONES)")
    versions = parse(Path(a.src).read_text(encoding="utf8"))
    if not versions:
        sys.exit("No se encontró ninguna versión en el Markdown.")

    articles = "\n".join(render(v, i == 0) for i, v in enumerate(versions))
    for pat, label in AUDIT + EXTRA_BAD:  # aviso temprano (la auditoría final es audit.py)
        m = re.search(pat, articles, re.I)
        if m:
            print(f"  ! posible dato sensible [{label}]: …{articles[max(0, m.start()-30):m.end()+30]}…")

    last = versions[0]
    sumario = f'{last["version"]}' + (f' · build {last["build"]}' if last["build"] else "")
    page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Changelog · Forjaz</title>
<meta name="description" content="Notas de cada versión de Forjaz: lo nuevo, lo que cambia y lo corregido, en frases cortas.">
<meta name="theme-color" content="#110e0b">
{HEAD_EXTRA}
{CSS}
</head><body>
{NAV.format(cur="").replace('<a href="/changelog/">', '<a href="/changelog/" aria-current="page">')}
<header class="pagehead"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> · Changelog</div>
  <h1>Changelog</h1>
  <p>Lo nuevo, lo que cambia y lo corregido en cada versión, de la más reciente a la más antigua. El detalle con capturas está en <a href="/avances/">Avances</a>.</p>
</div></header>
<main class="fh-cl">
{articles}
</main>
{FOOT}
<script src="/assets/js/site.js" defer></script>
</body></html>
"""
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(page, encoding="utf8")
    (OUT / "latest.json").write_text(json.dumps(dict(version=last["version"], build=last["build"], date=last["date"],
        anchor="v" + last["version"]), ensure_ascii=False, indent=2), encoding="utf8")
    print(f"Changelog listo: {len(versions)} versiones (última {sumario}). Ahora ejecuta: python tools/audit.py")


if __name__ == "__main__":
    main()
