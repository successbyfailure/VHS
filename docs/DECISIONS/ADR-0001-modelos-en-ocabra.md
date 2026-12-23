# ADR-0001: Los modelos los sirve oCabra, VHS sólo prepara y reensambla

**Status**: aceptado (retroactivo, recogido al migrar a Fulcrum)
**Date**: 2026-09-10

## Contexto

VHS necesita transcripción, diarización, traducción y escalado de vídeo y
fotos. Todos requieren modelos en GPU, y en la misma máquina corren otros
servicios de IA que compiten por la VRAM.

## Alternativas

- **Cargar los modelos dentro de VHS** (whisper, Real-ESRGAN… en el propio
  contenedor): sin dependencia externa, pero VHS tendría que gestionar VRAM,
  carga y expulsión, y chocaría con el resto de servicios.
- **Delegar en oCabra** (contrato OpenAI-compatible y su extensión Batch):
  oCabra ya gestiona VRAM, políticas de carga, expulsión y reparto entre
  tarjetas.

## Decisión

Delegar en oCabra. VHS trocea, valida, sube, sondea y reensambla; ffmpeg y
NVENC (ya afinados aquí) se quedan en VHS.

## Consecuencias

- Los tiempos dependen de qué tarjeta elija oCabra y de si el modelo está
  cargado (arranque en frío ~60 s).
- oCabra atiende un lote a la vez: la concurrencia de VHS no multiplica la del
  servidor.
- Sin oCabra disponible no hay transcripción ni escalado; la descarga y la
  conversión siguen funcionando.

Detalle y mediciones: `DOCS.md`, secciones «Trabajos persistentes y Batch» y
«Mejorar la resolución de un vídeo».
