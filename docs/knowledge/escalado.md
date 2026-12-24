---
nombre: Escalado
siguiente: 3
---

- #1 [problema] FlashVSR descarta fotogramas y redondea los fps
  - comprobado: 2026-12-24
  - enlaces: escalado#1, vhs/upscale.py, DOCS.md#Junturas entre segmentos con FlashVSR
  Sólo procesa 8n+1 fotogramas: de N devuelve 8k-3 y tira hasta 7 del final; además convierte 29,97 fps en 30. No da error: hay que contar lo que vuelve. VHS lo compensa en `temporal_pieces` desde 0.5.20.

- #2 [aprendizaje] Probar FlashVSR echa de la GPU a los modelos fijados
  - comprobado: 2026-12-24
  - enlaces: ocabra#3
  Pide 20 GB, así que oCabra expulsa de la 3090 a gemma4:26b y de paso a whisper, aunque estén en `pin`; vuelven solos en uno o dos minutos. Avisar antes de probar, y comprobar que están inactivos.
