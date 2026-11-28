# terra-mind.com

Sitio web de Terra Mind: extractos de hongos medicinales.

- `site/`: el sitio estático que publica Netlify (inicio, `/blog/`, `/turkey-tail/`).
- `src/`: las fuentes de cada página en Python. Para regenerar `site/` después de editar: `python3 src/build.py`.
- `netlify.toml`: le dice a Netlify que publique la carpeta `site/` sin paso de compilación.
