# Conocimiento del proyecto

Lo que se ha aprendido trabajando en este proyecto: por qué algo es así, cómo
se hace algo, qué falla, dónde está algo. Una entrada por cosa, en
`docs/knowledge/<tema>.md`; este índice lo genera el script y sólo lista las
vigentes. Léelo al empezar una tarea; abre una entrada sólo si te hace falta.

- Dentro de Fulcrum: `knowledge_search`, `knowledge_show`, `knowledge_add`,
  `knowledge_update`. Fuera: `python3 .fulcrum/bin/knowledge --help`.
- Tipos: `aprendizaje` (por qué es así), `receta` (cómo se hace), `problema`
  (algo que falla y no es una tarea), `decision` (enlaza su ADR) y
  `referencia` (dónde está algo).
- Escribe en el momento en que aprendes algo que costó encontrar, y corrige o
  marca obsoleta una entrada en cuanto veas que ya no es cierta. No edites
  este índice a mano.

## Desarrollo (`desarrollo`)

- desarrollo#1 [receta] Cómo pasar los tests
- desarrollo#2 [receta] Cada cambio sube la versión de parche

## Despliegue (`despliegue`)

- despliegue#1 [referencia] VHS en producción corre en esta máquina desde /docker/VHS
- despliegue#2 [aprendizaje] Watchtower despliega lo que hay en GHCR, no lo que construyes en local

## Escalado (`escalado`)

- escalado#1 [problema] FlashVSR descarta fotogramas y redondea los fps
- escalado#2 [aprendizaje] Probar FlashVSR echa de la GPU a los modelos fijados

## oCabra (`ocabra`)

- ocabra#1 [aprendizaje] Los modelos no corren en VHS: los sirve oCabra
- ocabra#2 [aprendizaje] oCabra atiende un lote a la vez y el arranque en frío cuesta ~60 s
- ocabra#3 [aprendizaje] Los tiempos de escalado dependen de qué tarjeta elija oCabra
- ocabra#4 [decision] El nivel intermedio de escalado es UltraSharpV2 Lite (PLKSR)

## Subtítulos y traducción (`subtitulos`)

- subtitulos#1 [aprendizaje] Los subtítulos se cortan por palabra y se trocean antes de traducir
- subtitulos#2 [aprendizaje] Un lote de traducción sólo vale si devuelve exactamente la lista numerada pedida

## Trabajos (`trabajos`)

- trabajos#1 [problema] Borrar un trabajo de descarga podía vaciar toda la caché
- trabajos#2 [aprendizaje] Un escalado de vídeo a medias no sobrevive a un reinicio
- trabajos#3 [aprendizaje] Las peticiones idénticas simultáneas se serializan por clave de caché
- trabajos#4 [decision] El portal va por trabajos y las rutas síncronas se conservan

## YouTube (`youtube`)

- youtube#1 [problema] 403 al descargar de YouTube aunque el probe funcione
