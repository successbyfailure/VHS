---
nombre: Mantenimiento
objetivo: Dependencias, imágenes Docker y despliegue al día sin romper el servicio
prioridad: P1
estado: activa
creada: 2026-12-23
siguiente: 5
---

- [x] #1 ¿Fusiono la puesta al día de dependencias, Python 3.14 y el nuevo watchtower?
  - tipo: pregunta
  - porque: El cambio está listo y probado en una rama aparte; integrarlo en la principal y publicarlo es decisión tuya
  - nota: Rama chore/actualizacion-20261218. CI en verde; 129 tests pasan en local, en la imagen estándar y en la GPU.
  - opciones: Fusionar ya (recomendada) — entra en la principal, se publica la imagen 0.5.19 y watchtower la despliega sola | Esperar — sigue en su rama y la imagen publicada no cambia
  - respuesta: Fusionar ya
  - ref: PR #15
  - hecho: 2026-12-23
  - actualizada: 2026-12-23
- [x] #2 Las imágenes usan dependencias al día y Python 3.14, y los tests ya no fallan sin clave de transcripción
  - porque: httpx sólo llegaba de rebote por otra librería y nueve tests fallaban si no había clave configurada
  - nota: Hecho en la rama chore/actualizacion-20261218 (commit 06f5da6), falta integrarlo.
  - ref: PR #15
  - hecho: 2026-12-23 · 4a4298a
  - actualizada: 2026-12-23
- [x] #3 El actualizador automático pasa a una versión mantenida
  - porque: El watchtower actual está archivado y ya no recibe arreglos; tras fusionar hay que recrear su contenedor en el servidor
  - nota: Tras fusionar: docker compose up -d watchtower en /docker/VHS (el despliegue actual sigue con containrrr/watchtower:latest).
  - ref: PR #15
  - hecho: 2026-12-23 · 4a4298a
  - actualizada: 2026-12-23
- [ ] #4 ¿Hay algo más que un agente no deba tocar sin preguntarte?
  - tipo: pregunta
  - porque: La lista de AGENTS.md la deduje del despliegue (.env, config, data, contenedores y main); sólo tú sabes si falta algo
  - ref: AGENTS.md#El proyecto
  - actualizada: 2026-12-23
