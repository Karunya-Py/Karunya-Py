# Profile art

Scripts that generate the images in `assets/`. Text is converted to SVG paths, so the fonts only need to exist on the machine that runs the scripts (Windows: Palatino Linotype and Consolas).

Needs Python with `pillow`, `numpy` and `fonttools`.

```bash
# hero (name reflected in the lake) and the section headers
python tools/hero_and_headers.py path/to/nunzio-guerrera-CHNCGHKp-2k-unsplash.jpg out/

# project cards: particle wave for agent-platform, myoglobin over pines for the protein project
python tools/project_cards.py path/to/downloads/ path/to/myoglobin-transparent.png out/

# avatar SVG (render it to PNG/JPEG in a browser, then upload; GitHub wants under 1 MB)
python tools/avatar.py path/to/nunzio-guerrera-CHNCGHKp-2k-unsplash.jpg out/
```
