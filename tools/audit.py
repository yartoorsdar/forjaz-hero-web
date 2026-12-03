#!/usr/bin/env python3
"""Auditoría de privacidad: ejecútala SIEMPRE antes de cada commit/push.

    python tools/audit.py

Revisa todos los archivos de la web (texto, nombres de archivo, comentarios HTML,
metadatos de imágenes y audio) buscando datos personales o internos. Sale con
código 1 si encuentra algo. Si existe tools/privado.py (no versionado) añade sus
patrones propios.
"""
import re, sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Falta Pillow: pip install pillow")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from privado import AUDIT as PRIVATE
except ImportError:
    PRIVATE = []

SKIP_DIRS = {".git", "node_modules", ".vercel", "__pycache__"}
SKIP_FILES = {"privado.py", "audit.py"}
TEXT_EXT = {".html", ".css", ".js", ".json", ".md", ".py", ".txt", ".svg", ".xml", ".webmanifest", ".gitignore"}

GENERIC = [
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "correo electrónico"),
    (r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "dirección IP"),
    (r"\b192\.168\.|\b10\.0\.\d|\blocalhost\b|127\.0\.0\.1", "host/IP local"),
    (r"[A-Za-z]:\\[\w\\. -]{3,}", "ruta de Windows"),
    (r"(?<![\w])[A-Za-z]:/[\w. -]{2,}", "ruta de Windows (barras)"),
    (r"Program Files", "ruta de Windows"),
    (r"/Users/\w+|/home/\w+", "ruta de usuario"),
    (r"(?i)\b(?:ssh|scp)\s+\w+@", "acceso SSH"),
    (r":\d{4,5}\b(?![\d.])(?=[/\s\"'<])", "posible puerto"),
    (r"(?i)api[_-]?key|secret|passw(?:or)?d|bearer\s+[a-z0-9]|ghp_[A-Za-z0-9]{10,}|github_pat_|sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{12,}|-----BEGIN", "clave/secreto"),
    (r"<!--", "comentario HTML"),
]

problems = []


def report(path, line, label, snippet):
    problems.append((path.relative_to(ROOT).as_posix(), line, label, snippet.strip()[:110]))


def scan_text(path: Path):
    try:
        text = path.read_text(encoding="utf8")
    except UnicodeDecodeError:
        text = path.read_text(encoding="latin-1")
    # nombre de archivo
    for pat, label in GENERIC[:1] + PRIVATE:
        if re.search(pat, path.name, re.I):
            report(path, 0, "nombre de archivo: " + label, path.name)
    text = text.replace("forjazapp@gmail.com", "")  # el correo público del juego
    for n, line in enumerate(text.splitlines(), 1):
        if path.suffix in (".css",) and "<!--" in line:
            continue
        for pat, label in GENERIC + [(p, l) for p, l in PRIVATE]:
            flags = re.I if (pat, label) in PRIVATE else 0
            m = re.search(pat, line, flags)
            if m:
                s = line[max(0, m.start() - 30): m.end() + 30]
                report(path, n, label, s)


def scan_image(path: Path):
    try:
        im = Image.open(path)
        im.load()
    except Exception as e:
        report(path, 0, "imagen ilegible", str(e)); return
    ex = im.getexif() if hasattr(im, "getexif") else {}
    if len(ex):
        report(path, 0, "EXIF presente", str(dict(list(ex.items())[:3])))
    for k in im.info:
        if k.lower() in ("exif", "xmp", "icc_profile", "photoshop", "comment", "software", "author", "description") or k.lower().startswith("xml"):
            report(path, 0, "metadato de imagen: " + k, str(im.info[k])[:60])
    raw = path.read_bytes()
    head = raw[:65536]
    for marker in (b"Exif\x00\x00", b"http://ns.adobe.com", b"<x:xmpmeta", b"Photoshop 3.0", b"ICC_PROFILE"):
        if marker in head:
            report(path, 0, "marcador de metadatos", marker.decode("latin-1"))


def scan_audio(path: Path):
    raw = path.read_bytes()
    if raw[:3] == b"ID3":
        report(path, 0, "etiqueta ID3 presente", "")
    if raw[-128:-125] == b"TAG":
        report(path, 0, "etiqueta ID3v1 presente", "")


def main():
    nfiles = 0
    counts = {}
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts) or p.name in SKIP_FILES:
            continue
        nfiles += 1
        ext = p.suffix.lower()
        counts[ext] = counts.get(ext, 0) + 1
        if ext in TEXT_EXT or p.name in (".gitignore", ".vercelignore"):
            scan_text(p)
        elif ext in (".jpg", ".jpeg", ".png", ".webp", ".gif", ".ico"):
            scan_image(p)
        elif ext == ".mp3":
            scan_audio(p)
    print(f"Archivos revisados: {nfiles}  ({', '.join(f'{k or 'sin ext'}: {v}' for k, v in sorted(counts.items()))})")
    print(f"Patrones genéricos: {len(GENERIC)} · privados: {len(PRIVATE)} · comprobación de EXIF/XMP/ICC en imágenes y ID3 en audio")
    if problems:
        print(f"\n❌ {len(problems)} hallazgo(s):")
        for f, n, label, s in problems[:80]:
            print(f"  {f}:{n}  [{label}]  {s}")
        if len(problems) > 80:
            print(f"  … y {len(problems) - 80} más")
        sys.exit(1)
    print("\n✅ Limpio: ningún patrón sensible, sin metadatos en imágenes ni audio.")


if __name__ == "__main__":
    main()
