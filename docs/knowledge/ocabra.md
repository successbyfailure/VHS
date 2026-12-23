---
nombre: oCabra
siguiente: 5
---

- #1 [aprendizaje] Los modelos no corren en VHS: los sirve oCabra
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Trabajos persistentes y Batch, ADR-0001
  Transcripción, diarización, traducción y escalado (vídeo y fotos) van a oCabra (contrato OpenAI-compatible más su extensión Batch). VHS trocea, valida, reenvía y reensambla. Ver ADR-0001.

- #2 [aprendizaje] oCabra atiende un lote a la vez y el arranque en frío cuesta ~60 s
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Trabajos persistentes y Batch, DOCS.md#Traducción
  Más BATCH_JOB_CONCURRENCY no multiplica lo que sirve el servidor: los lotes esperan en cola (`ocabra.queue_position`). La traducción usa hasta 4 peticiones a la vez porque oCabra publica 4 slots. Al medir tiempos, descarta la primera petición si el modelo no estaba cargado. Límites: 50 000 peticiones por lote y 512 MB por fichero.

- #3 [aprendizaje] Los tiempos de escalado dependen de qué tarjeta elija oCabra
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Fotos: escalado 4x, DOCS.md#Rendimiento medido (RTX 3090, salida 1080p)
  oCabra reparte entre una RTX 3090 y una 3060 según la memoria libre; la 3060 tarda casi el doble. Para prometer tiempos al usuario usa el peor caso. Los fps de UPSCALE_MODELS alimentan el aviso de la UI y deben ser medidos.

- #4 [decision] El nivel intermedio de escalado es UltraSharpV2 Lite (PLKSR)
  - comprobado: 2026-12-23
  - enlaces: ADR-0003
  Más rápido, menos VRAM y mejor SSIM que ESRGAN; DAT descartado por ir sólo en fp32.
