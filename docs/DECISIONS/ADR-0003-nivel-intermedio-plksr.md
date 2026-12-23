# ADR-0003: El nivel intermedio de escalado usa PLKSR (UltraSharpV2 Lite)

**Status**: aceptado (retroactivo, recogido al migrar a Fulcrum)
**Date**: 2026-09-10

## Contexto

Entre el nivel rápido (Real-ESRGAN Compact, 53 fps) y el de máxima calidad
(FlashVSR, 2,1 fps y 19 GB de VRAM) hacía falta un nivel con más detalle que
cupiera también en la RTX 3060.

## Alternativas

Medido sobre el mismo clip en la 3060:

| pesos | arquitectura | fps | VRAM | SSIM |
|---|---|---|---|---|
| 4x-UltraSharpV2_Lite | PLKSR (fp16) | 6,06 | 789 MiB | 0,917 |
| 4x-UltraSharp | ESRGAN (fp16) | 2,48 | 4,1 GB | 0,896 |
| 4x-UltraSharpV2 | DAT (sólo fp32) | 0,30 | 4,3 GB | 0,914 |

Otros pesos ESRGAN (Remacri, Siax, x4plus) cuestan lo mismo que UltraSharp;
NMKD-Superscale se descartó por inventar textura.

## Decisión

PLKSR (UltraSharpV2 Lite): gana a la vez en velocidad, VRAM y SSIM. DAT queda
descartado: sin fp16 pierde los tensor cores y es más lento que la difusión.

## Consecuencias

- Cambiar de pesos es registrar el `.pth` en oCabra y editar
  `UPSCALE_MODELS`; el worker (spandrel) detecta arquitectura, precisión y
  escala solo.
- El SSIM penaliza el detalle sintetizado: para elegir pesos hay que mirar las
  imágenes.

Detalle: `DOCS.md`, «Elegir pesos» y «Arquitecturas: PLKSR gana».
