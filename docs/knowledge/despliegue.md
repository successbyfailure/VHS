---
nombre: Despliegue
siguiente: 3
---

- #1 [referencia] VHS en producción corre en esta máquina desde /docker/VHS
  - comprobado: 2026-12-23
  - enlaces: docker-compose-gpu.yml, docker-compose.yml
  Contenedores `vhs` (imagen `ghcr.io/successbyfailure/vhs-gpu:latest`) y `vhs-watchtower`, levantados con compose desde /docker/VHS. Usan el `.env` de la raíz (no versionado; plantilla en `example.env`, el servicio `env_sync` añade las variables nuevas), `config/` (cookies de yt-dlp) y `data/` (caché, trabajos, log de uso).

- #2 [aprendizaje] Watchtower despliega lo que hay en GHCR, no lo que construyes en local
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Problemas Comunes, .github/workflows/docker-image.yml
  El CI publica `vhs` y `vhs-gpu` en GHCR al hacer push a main (y tres veces al mes por cron). Watchtower (scope `vhs`, cada 5 min) sustituye cualquier imagen construida en local por la del registro. Publicar = fusionar en main; no hay paso manual.
