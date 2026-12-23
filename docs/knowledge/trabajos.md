---
nombre: Trabajos
siguiente: 5
---

- #1 [problema] Borrar un trabajo de descarga podía vaciar toda la caché
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Todo pasa por el panel de trabajos, tests/test_job_cleanup.py
  El resultado de una descarga vive en la caché compartida, no en el directorio del trabajo. Por eso esos trabajos llevan `result_external` y al borrarlos sólo se limpia su propio directorio; sin esa marca se hacía rmtree de CACHE_DIR. Hay tests que lo vigilan (test_job_cleanup).

- #2 [aprendizaje] Un escalado de vídeo a medias no sobrevive a un reinicio
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Cola de trabajos (recomendado)
  Los trabajos de escalado van de uno en uno (la GPU es el cuello) y se cancelan entre segmentos, nunca a mitad. Si VHS se reinicia con uno en curso, queda en error: no es reanudable. Los de transcripción sí se reanudan, porque guardan los ids de los lotes de oCabra.

- #3 [aprendizaje] Las peticiones idénticas simultáneas se serializan por clave de caché
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Problemas Comunes, tests/test_cache_lock.py
  Desde 0.3.1 un lock por clave de caché hace que la primera genere el fichero y el resto lo reutilice. Si vuelve a aparecer «Unable to rename file … .part», ese camino se salta el lock.

- #4 [decision] El portal va por trabajos y las rutas síncronas se conservan
  - comprobado: 2026-12-23
  - enlaces: ADR-0002
  Devolver 202 en las rutas existentes habría roto a los scripts que las usan; el portal usa rutas de trabajos propias con la misma validación.
