# ADR-0002: El portal usa trabajos, pero las rutas síncronas se mantienen

**Status**: aceptado (retroactivo, recogido al migrar a Fulcrum)
**Date**: 2026-11-20

## Contexto

El portal esperaba en la petición a que terminara la descarga, conversión o
transcripción. Con trabajos largos (escalado, lotes en oCabra) eso obligaba a
dejar la pestaña abierta y no se veía en qué fase iba cada cosa.

## Alternativas

- **Convertir las rutas existentes** (`/api/download`, `/api/ffmpeg/upload`,
  `/api/transcribe/upload`) para que devuelvan `202` y un trabajo: una sola
  forma de hacerlo, pero rompe a los scripts y clientes que ya las usan.
- **Rutas nuevas de trabajos para el portal** (`/api/jobs/media`,
  `/api/jobs/upload`) y conservar las síncronas con la misma validación.

## Decisión

Rutas nuevas para el portal; las síncronas se mantienen. Todo lo del portal
(descargas, conversiones, transcripciones, escalado de vídeo y fotos) se
gestiona desde «Mis trabajos», asociado a una cookie anónima de sesión.

## Consecuencias

- Dos caminos que comparten validación: un cambio de reglas va en los dos.
- Dos colas: `MEDIA_JOB_CONCURRENCY` (red y CPU) y `BATCH_JOB_CONCURRENCY`
  (espera a oCabra); el escalado de vídeo va en serie.
- El resultado de una descarga vive en la caché compartida (`result_external`):
  borrar el trabajo no debe tocar la caché.

Detalle: `DOCS.md`, «Todo pasa por el panel de trabajos».
