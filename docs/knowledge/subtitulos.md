---
nombre: Subtítulos y traducción
siguiente: 3
---

- #1 [aprendizaje] Los subtítulos se cortan por palabra y se trocean antes de traducir
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Cortes por pausa en vez de a prorrata
  Con los tiempos por palabra de Whisper cada subtítulo empieza y acaba donde se habla (el reparto a prorrata desfasaba 0,8 s de mediana). El troceado va antes de traducir y deja margen (TRANSLATION_EXPANSION) para que la traducción quepa en dos líneas sin re-partir.

- #2 [aprendizaje] Un lote de traducción sólo vale si devuelve exactamente la lista numerada pedida
  - comprobado: 2026-12-23
  - enlaces: DOCS.md#Traducción
  Contar líneas no basta: una continuación o un número repetido cuadraban el recuento y movían texto de segmento. Si no cuadra, el lote se repite segmento a segmento. Los segmentos vacíos no se mandan: traducir "" devolvía vacío y abortaba el trabajo.
