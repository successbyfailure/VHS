---
nombre: YouTube
siguiente: 2
---

- #1 [problema] 403 al descargar de YouTube aunque el probe funcione
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Problemas Comunes, README.md#Requisitos
  Casi siempre es yt-dlp desactualizado o falta el runtime JS (deno, o node 20+). Las imágenes traen deno: `docker exec vhs deno --version`. Las cookies van en config/cookies.txt (YTDLP_COOKIES_FILE).
