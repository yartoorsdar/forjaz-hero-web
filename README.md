# Forjaz · web pública

Web estática (HTML + CSS + JS, sin dependencias ni paso de compilación) del juego **Forjaz**:
inicio con la información y capturas reales, y la sección **Avances** con un informe por sesión de trabajo.

- Se despliega en Vercel directamente desde esta carpeta (raíz del repositorio).
- Cada `git push` a `main` publica una versión nueva.
- Todo el material (capturas, iconos, música) es propio del proyecto.

## Estructura

```
index.html              inicio (qué es, clases, duelo, mundo, sistemas, plataformas, música, galería)
avances/index.html      índice de informes (se regenera con tools/add_report.py)
avances/reports.json    datos de los informes (título, fecha, resumen, portada, estado)
avances/<slug>/         un informe: index.html + img/
assets/                 css, js, fuentes (autoalojadas), imágenes, audio
tools/add_report.py     añade o actualiza un informe
tools/add_changelog.py  genera /changelog/ desde las notas de versión del juego
tools/audit.py          auditoría de privacidad (obligatoria antes de cada push)
vercel.json             URLs limpias, cabeceras de seguridad y caché
```

## Probar en local

```powershell
python -m http.server 8899
```

y abrir en el navegador la página local del puerto 8899.

## Añadir o actualizar un informe de avances

Un informe es una carpeta con `index.html` y, junto a él, una carpeta `img/` con sus capturas
(las rutas dentro del HTML son `img/nombre.jpg`).

1. Desde la raíz del repositorio:

   ```powershell
   python tools/add_report.py --src RUTA\al\informe\index.html --slug noche-28 `
     --short "Noche del 28" --title "Noche del 28 de noviembre" `
     --date "28 nov 2026 · noche" --order 2026-11-28T22 --status cerrado `
     --summary "Una frase para la tarjeta del índice."
   ```

   - `--slug`: nombre de la carpeta y de la URL (`/avances/noche-28`). Si ya existe, se **sobrescribe**
     (así se actualiza un informe «en curso»: vuelve a ejecutar el mismo comando).
   - `--order`: clave para ordenar (más reciente = mayor). Usa `AAAA-MM-DDTHH`.
   - `--status`: `cerrado` o `curso` (muestra la etiqueta «en curso»).
   - `--cover`: portada de la tarjeta (por defecto, la primera imagen del informe).
   - `--short`: nombre corto; sirve para que un enlace «Informe anterior» apunte a la página local.

   El script sanea el texto, quita los metadatos de las imágenes, genera la página con el estilo de la web,
   actualiza `avances/reports.json` y regenera el índice.

2. Auditar (debe terminar con ✅):

   ```powershell
   python tools/audit.py
   ```

3. Subir:

   ```powershell
   git add -A
   git commit -m "Avances: informe de la noche del 28"
   git push
   ```

   Vercel despliega solo en un minuto.

> `tools/privado.py` (reglas privadas de saneado y de auditoría) **no está en el repositorio**: vive solo en el
> equipo del autor, a propósito, porque nombra justo lo que no debe publicarse. Sin él, los scripts aplican solo
> las reglas genéricas (rutas, IPs, correos, claves, metadatos).

## Changelog por versión

La página `/changelog/` (lista por versión con Nuevo / Cambios / Corregido) se genera desde las notas de versión
del juego (`Docs/Versiones.md` del repo del juego). Tras añadir una versión allí:

```powershell
python tools/add_changelog.py --src "<ruta a Versiones.md>"
python tools/audit.py
```

(`--src <ruta a Versiones.md>`, o la variable `FORJAZ_VERSIONES`). Escribe `changelog/index.html` y `changelog/latest.json`
(la portada muestra con él «Última versión»). Aplica las mismas reglas de privacidad que los informes.

## Dominio propio

El dominio `forjaz.app` se añade en Vercel: proyecto → **Settings → Domains → Add**. Con el dominio comprado en
Vercel, el DNS queda configurado solo. Si se compra en otro registrador, Vercel indica el registro `A`/`CNAME`
que hay que crear. Conviene añadir también `www.forjaz.app` con redirección al dominio principal.

## Privacidad (norma del repositorio)

Antes de cada push: `python tools/audit.py`. Revisa texto, nombres de archivo, comentarios HTML, EXIF/XMP/ICC de
las imágenes y etiquetas ID3 del audio. No deben aparecer correos, nombres reales, cuentas, IPs o hosts locales,
rutas de disco, puertos, claves, enlaces privados ni costes. El repositorio del juego es privado y **nunca** se
sube: este repositorio solo contiene la web.

## Guías de clase
Las páginas de `/clases/` se generan con `python tools/guias.py` (el contenido vive en ese archivo). No se editan a mano.
