# tttclassic.com

Official website and documentation for **TTT Classic** (Trouble in Terrorist Town for Half-Life / GoldSrc).

## Structure

- `content/` — Source files for the guides (`commands/`, `dedicated_server/`, `mapping/`, `jack_setup/`, `entity_menu/`, `workshop/`, `player_models/`), one file per section, ordered by each folder's `_order.txt`.
- `build.py` — Zero-dependency Python 3 script that compiles `content/` into `_site/` (HTML pages, `assets/search-index.js`, `assets/search-index.json`, plus static assets).
- `assets/` — VGUI2 stylesheet (`style.css`), client script (`site.js`), and icons.
- `images/` — Site screenshots (`images/site/`) and per-guide screenshots (`images/<guide>/`).

## Updating Guides

1. Edit or add section files under `content/<guide>/`.
2. Preview locally (optional):
   ```
   python build.py
   ```
   This builds the site into `_site/` (gitignored).
3. Commit and push to `main`. The `.github/workflows/deploy.yml` GitHub Actions workflow builds the site into `_site/` and deploys only the built output to GitHub Pages.
