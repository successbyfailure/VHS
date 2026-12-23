---
nombre: Desarrollo
siguiente: 3
---

- #1 [receta] Cómo pasar los tests
  - comprobado: 2026-12-23
  - enlaces: tests/
  `pip install -r requirements.txt pytest` en un venv (el Python del sistema no trae jinja2 y la colección falla) y `python -m pytest -q`. 129 tests en ~4 s, sin red ni GPU: oCabra y yt-dlp se simulan. main.py carga el `.env` con load_dotenv.

- #2 [receta] Cada cambio sube la versión de parche
  - comprobado: 2026-12-23
  - enlaces: AGENTS.md#Versionado
  La versión vive en `versions.json` (clave `vhs`) y en el campo Versión del README; el fragmento de AGENTS.md sube las dos. Los commits llevan la versión entre paréntesis: `feat: … (0.5.18)`.
