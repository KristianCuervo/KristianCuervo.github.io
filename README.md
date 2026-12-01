# Portfolio

Static site: plain HTML + one stylesheet, no build step. Served by GitHub Pages from the `main` branch root.

- `index.html` landing / bio, `art.html`, `maths.html`, `webshop.html`
- `style.css` all styling; colours are CSS variables at the top
- `fonts/` IBM Plex Serif Text (450) and SemiBold (600), self-hosted, SIL OFL 1.1

Preview locally: `python3 -m http.server` then open http://localhost:8000.

## Adding a Small doors print

`python3 tools/add_print.py Streetname_Number.jpg`, then paste the printed line into `prints` in `small-doors.html`.
