# Profile tools

- `python tools/build.py` redraws the artwork in `assets/` and rewrites `README.md`. Edit `tools/projects.json` to add or change a project.
- `python tools/stats.py` refreshes `assets/stats.svg`, `contrib.svg` and `languages.svg` from the GitHub API. It needs `GH_TOKEN`. The workflow in `.github/workflows/stats.yml` runs it every day, so you rarely need to.
- `theme.py` holds the colours and drawing helpers. `icons.json` holds the brand logos (from simple-icons). `photo.jpg` is the photo used in the banner.
