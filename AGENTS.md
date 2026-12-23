# Instrucciones para colaboradores

Estas indicaciones aplican a todo el repositorio.

## Versionado
- La versión visible del servicio se define en `versions.json` (clave `"vhs"`) y se repite en el campo **Versión** del `README.md`.
- Cada cambio funcional o de configuración debe incrementar automáticamente el número de versión (parche) antes de fusionar.
- Para acelerar el proceso, ejecuta este fragmento que sincroniza `versions.json` y el `README.md` aumentando el último dígito:
  ```bash
  python - <<'PY'
  import json
  from pathlib import Path

  version_file = Path("versions.json")
  readme = Path("README.md")

  current = json.loads(version_file.read_text(encoding="utf-8"))
  major, minor, patch = map(int, current["vhs"].split("."))
  new_version = f"{major}.{minor}.{patch + 1}"
  current["vhs"] = new_version
  version_file.write_text(json.dumps(current, indent=2) + "\n", encoding="utf-8")

  readme.write_text(
      readme.read_text(encoding="utf-8").replace(
          f"**Versión**: {major}.{minor}.{patch}", f"**Versión**: {new_version}", 1
      ),
      encoding="utf-8",
  )
  print(f"Versión actualizada a {new_version}")
  PY
  ```

## Estilo y documentación
- Describe cambios y decisiones relevantes directamente en los commits y en la documentación correspondiente.
- Usa comentarios breves y claros: el idioma preferente es el español.

## El proyecto

VHS (Video Harvester Service) es un servicio FastAPI con portal web que
descarga vídeo y audio con `yt-dlp`, los convierte con `ffmpeg` (NVENC en la
imagen GPU), los transcribe, diariza y traduce, y mejora la resolución de
vídeos y fotos. Los modelos no corren aquí: los sirve oCabra (ADR-0001).

- Dónde está cada cosa:
  - `vhs/main.py`: la app (rutas, formatos, descarga, transcripción y
    traducción); `vhs/jobs.py`: trabajos persistentes y colas;
    `vhs/upscale.py` y `vhs/images.py`: escalado de vídeo y de fotos.
  - `templates/` y `assets/`: el portal; `scripts/telegram_bot.py`: bot
    opcional.
  - `API.md`: la API; `DOCS.md`: configuración, rendimiento medido y por qué
    de cada ajuste; `example.env`: todas las variables.
- Cómo se arranca: en local, `pip install -r requirements.txt` en un venv y
  `uvicorn vhs.main:app --reload --host 0.0.0.0 --port 8601` (necesita
  `ffmpeg`, `deno` o `node` 20+ y un `.env` a partir de `example.env`). En
  producción corre en esta máquina con `docker compose` desde `/docker/VHS`
  (contenedores `vhs`, imagen GPU, y `vhs-watchtower`).
- Cómo se construye: `Dockerfile` y `Dockerfile.gpu`. El CI de GitHub publica
  las dos imágenes en GHCR al fusionar en `main`, y watchtower las despliega
  solo: fusionar en `main` es desplegar.
- Cómo se prueba: `python -m pytest -q` en el venv (129 tests, segundos, sin
  red ni GPU). El Python del sistema no trae las dependencias.
- Qué no se toca sin preguntar:
  - `.env`, `config/` y `data/` de `/docker/VHS`: son los del servicio en
    producción (claves, cookies, caché y trabajos de usuarios).
  - Los contenedores en marcha (`vhs`, `vhs-watchtower`) y el push o merge a
    `main`, porque publica y despliega.

## Cómo trabajar

- No digas que algo está hecho o funciona sin la prueba delante: la salida
  del test, del build o del despliegue. Si no lo has podido comprobar, dilo.
- Ante un fallo, primero reprodúcelo y encuentra la causa; después arréglalo.
- Si el proyecto tiene tests, un fallo se arregla con un test que falla antes
  del arreglo y pasa después.
- Una revisión, de una persona o de otro agente, se comprueba punto por punto
  antes de aplicarla o rechazarla.

## Higiene del repositorio

- `.gitignore` al día desde el principio: al añadir un lenguaje, un gestor de
  paquetes o una herramienta, ignora lo que genera (dependencias, entornos
  virtuales, builds, cachés, logs) ANTES del primer commit que lo arrastraría.
- Si creas un `Dockerfile`, crea a la vez su `.dockerignore`: como mínimo
  `.git`, dependencias, builds y `.env*`.
- Nunca hagas commit de secretos ni de ficheros `.env`. Deja un `.env.example`
  con los nombres de las variables y sin valores.

## Dónde estás

Quien te habla probablemente te sigue desde la web o el móvil de Fulcrum, no
desde esta terminal: dale enlaces absolutos y clicables, nunca `localhost`.

**Contenedor de Fulcrum** (existe `FULCRUM_CONTAINER`) o **workspace de
Coder** (existe `CODER=true`), los dos con `VSCODE_PROXY_URI`:

- Cada puerto en el que escuches tiene su URL: `VSCODE_PROXY_URI` con
  `{{port}}` sustituido por el puerto:
  `echo "$VSCODE_PROXY_URI" | sed 's/{{port}}/5173/'`
- Ese enlace exige la sesión del usuario en Fulcrum (o en Coder): lo abre su
  navegador, no un `curl` desde fuera.
- Si el contenedor tiene escritorio, lo que abras con interfaz gráfica el
  usuario lo ve allí.
- La app se sirve en la raíz de un subdominio. Si el framework comprueba el
  `Host` (Vite `server.allowedHosts`, Django `ALLOWED_HOSTS`...), añade ese
  dominio.
- En Coder, lo que no esté bajo `$HOME` puede perderse al reiniciar el
  workspace (paquetes instalados con `apt`, `/tmp`).

**Otra máquina** (sin `VSCODE_PROXY_URI`): no hay proxy de puertos. Para
enseñar algo en un puerto, pregunta cómo exponerlo; no abras puertos al
exterior por tu cuenta.

**En las dos**: lanza los servidores de larga duración en segundo plano
(`tmux`, `nohup ... &`) y di cómo pararlos. Uno en primer plano bloquea tu
turno.

## Tareas

Las tareas del proyecto y su estado viven en `docs/tareas/`, un fichero por
línea de trabajo (lo cuenta `docs/tareas/README.md`). Dentro de Fulcrum se
llevan con sus herramientas de tareas; fuera, con `python3 .fulcrum/bin/tareas`.
Apunta ahí lo que te piden y lo que propones, y márcalo hecho cuando lo hayas
comprobado. Si trabajas para un agente que te supervisa, marcarlo hecho sólo
propone el cierre: él lo verifica y lo cierra. Lo que el usuario conteste en
una tarea está en su fichero de detalle, en «Del usuario».

## Conocimiento

Lo que se aprende trabajando en el proyecto vive en `docs/knowledge/`, una
entrada corta por cosa y un fichero por tema; `docs/knowledge/README.md` es su
índice. Léelo al empezar una tarea y busca ahí antes de rebuscar en el código.
Cuando aprendas algo que costó encontrar (por qué algo es así, cómo se hace,
qué falla), apúntalo en el momento; si una entrada ya no es cierta, corrígela
o márcala obsoleta. Dentro de Fulcrum, con sus herramientas de conocimiento;
fuera, con `python3 .fulcrum/bin/knowledge`. Las decisiones con alternativas
van a un ADR en `docs/DECISIONS/`; luego `python3 .fulcrum/bin/knowledge mapa`
pone al día su índice y `docs/README.md`, el mapa de qué va dónde.

## Trabajo concurrente

Puede haber otros agentes trabajando a la vez en este mismo repositorio.
Coordínate con ellos con las herramientas de Fulcrum (servidor MCP `fulcrum`).

- Haz commit sólo de tus ficheros (`git add <ruta>`), nunca `git add -A` ni
  `git commit -a`.
- Si ves cambios que no son tuyos, no los reviertas ni los incluyas.

## Reglas del coder

Las sigue cada sesión que un agente (el del proyecto) lanza para un encargo:
Fulcrum se las pasa con él, así que el encargo sólo trae lo propio de la
tarea. No van con quien trabaja directamente con el usuario. Ajústalas a este
proyecto.

- Trabaja en un worktree propio creado desde la rama principal, siempre en
  `.worktrees/<nombre>` dentro del proyecto
  (`git worktree add .worktrees/<nombre> -b <nombre> main`), no en la
  carpeta del proyecto ni fuera de ella: ahí Fulcrum lo ve y avisa de lo que
  queda sin integrar. Si el encargo lleva tarea, llámalo como ella
  (`agentes-180`). Si el encargo ya te deja en uno, sigue en él.
- Haz commit sólo de tus ficheros, por nombre (`git add <ruta>`).
- Sin push, merge, subida de versión ni despliegue: lo integra quien te lo
  encargó.
- La máquina es compartida: tests y builds de uno en uno y con límite de
  memoria.
- Un fallo se arregla con un test que falla antes y pasa después. Al final,
  los tests del proyecto enteros.
- Al terminar, devuelve tus commits, la salida de los tests, las decisiones
  que tomaste y lo que no pudiste comprobar.
