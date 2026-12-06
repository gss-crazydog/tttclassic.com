# tttclassic.com

Official website and documentation for **TTT Classic** (Trouble in Terrorist Town for Half-Life / GoldSrc).

## Structure

- `content/` — Source files for the 5 guides (`commands/`, `mapping/`, `entity_menu/`, `workshop/`, `player_models/`), one numbered file per section.
- `build.py` — Zero-dependency Python 3 script that compiles `content/` into `index.html`, `guides.html`, the 5 guide pages (`commands.html`, `mapping.html`, `entity_menu.html`, `workshop.html`, `player_models.html`), and `assets/search-index.js`.
- `assets/` — VGUI2 stylesheet (`style.css`), client script (`site.js`), icons, and generated `search-index.js`.
- `images/` — Site screenshots (`images/site/`) and per-guide screenshots (`images/<guide>/`).

## Updating Guides

1. Edit or add section files under `content/<guide>/`.
2. Run:
   ```
   python build.py
   ```
3. Commit and push to GitHub. GitHub Pages serves the repository root directly (`.nojekyll` and `CNAME` are included).
