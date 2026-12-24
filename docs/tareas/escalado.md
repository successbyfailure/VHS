---
nombre: Escalado de vídeo y fotos
objetivo: Mejorar la resolución de vídeos y fotos con los modelos de oCabra, con tiempos y límites honestos
prioridad: P2
estado: activa
creada: 2026-12-23
siguiente: 3
---

- [ ] #1 Que el nivel de máxima calidad no deje saltos entre los trozos del vídeo
  - estado: en_curso
  - porque: FlashVSR arrastra estado entre fotogramas y cada trozo de 60 s empieza en frío; el solape que lo evitaría se nombra en el código pero no existe
  - nota: Primero reproducir: escalar con FlashVSR un clip que cruce un corte de segmento y mirar la juntura. Si hay costura, solapar y descartar el calentamiento. UPSCALE_SEGMENT_OVERLAP sólo aparece en el docstring, no en la configuración.
  - ref: vhs/upscale.py
  - por: rama escalado-1
  - revisar: 2026-12-24 · Arreglado y probado en la rama escalado-1 (0.5.20); falta fusionar y desplegar, que lo decide el usuario
  - actualizada: 2026-12-24
- [x] #2 La guía de configuración del escalado de vídeo lista los tres niveles que se usan de verdad
  - porque: El ejemplo de la documentación sólo trae dos modelos y no incluye el nivel intermedio que ya está en la configuración
  - ref: DOCS.md#Configuración
  - hecho: 2026-12-24 · 054e898
  - actualizada: 2026-12-24
