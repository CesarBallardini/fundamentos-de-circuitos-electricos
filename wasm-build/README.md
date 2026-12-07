# ngspice compilado a WebAssembly

Esta carpeta compila [ngspice](https://ngspice.sourceforge.io/) como biblioteca compartida (`--with-ngshared`)
a WebAssembly con Emscripten, dentro de Docker. El resultado son dos archivos que usa el widget de SPICE del sitio:

- `docs/assets/js/ngspice/ngspice.js`: módulo ES6 que exporta la fábrica `createNgspice`.
- `docs/assets/js/ngspice/ngspice.wasm`: el simulador.

## Versiones fijas

| Componente | Versión | Cómo se fija |
| --- | --- | --- |
| Emscripten | `emscripten/emsdk:7.0.3` (emcc 7.0.3) | tag y digest `sha256:703408bd…6a11` en el `Dockerfile` |
| ngspice | 47 (última estable en SourceForge) | `NGSPICE_VERSION` y `NGSPICE_SHA256` en el `Dockerfile`; la descarga se verifica con `sha256sum -c` |

Para subir de versión, cambiar esos valores juntos, volver a compilar y correr la prueba de humo; si un parche de
`patches/` deja de aplicar, la compilación falla y hay que rehacerlo contra la versión nueva.

## Requisitos

- Docker con BuildKit (Docker Desktop o Docker Engine 23 o posterior).
- Bash. En Windows sirve Git Bash: `build.sh` exporta `MSYS_NO_PATHCONV=1` y convierte las rutas con `cygpath`.
- Unos 5 GB libres para la imagen de emsdk (3,3 GB) y la caché de compilación. Después de compilar se pueden
  liberar con `docker builder prune -f` y `docker rmi emscripten/emsdk:7.0.3`.
- Node 18 o posterior sólo para la prueba de humo (o un contenedor `node`).

## Compilar

Desde la raíz del repositorio:

```bash
wasm-build/build.sh
```

El script ejecuta `docker build --target artifacts --output type=local,...` sobre esta carpeta y copia
`ngspice.js` y `ngspice.wasm` a `docs/assets/js/ngspice/`. No quedan contenedores: la etapa final del `Dockerfile`
es `FROM scratch` y sólo contiene los dos archivos. Variables opcionales:

- `OUT_DIR=<carpeta>`: otra carpeta de destino.
- `DOCKER_ARGS=--no-cache`: compilar desde cero.

La primera compilación tarda unos minutos (descarga de la imagen y de ngspice, `configure` y `make`); las
siguientes reutilizan la caché de Docker.

## Qué hace el Dockerfile

1. Descarga `ngspice-47.tar.gz` y verifica su sha256.
2. Aplica, en orden alfabético, todos los `patches/*.patch` con `patch -p1`. Si uno no aplica, la compilación
   se detiene. Los archivos `*.patch.example` se ignoran.
3. `emconfigure ./configure --host=wasm32-unknown-emscripten --with-ngshared --disable-debug --without-x
   --disable-openmp --disable-xspice --disable-osdi --with-readline=no --with-fftw3=no --prefix=/ngspice`.
4. `emmake make STATIC= libngspice_la_CFLAGS= libngspice_la_LDFLAGS=`. Con `--with-ngshared`, ngspice pasa
   `-shared` a libtool en cada objeto, y libtool, que bajo Emscripten no admite bibliotecas compartidas, falla con
   "cannot build a shared library". Vaciar esas variables produce un único `src/.libs/libngspice.a` estático.
5. Enlaza con `em++` (el modelo HICUM L2 es C++) un módulo ES6 (`-sMODULARIZE=1 -sEXPORT_ES6=1
   -sEXPORT_NAME=createNgspice -sENVIRONMENT=web,worker,node`) con memoria y tabla crecientes, las funciones
   `ngSpice_Init`, `ngSpice_Command`, `ngSpice_Circ`, `ngGet_Vec_Info`, `ngSpice_AllVecs`, `ngSpice_CurPlot`,
   `ngSpice_AllPlots`, `malloc` y `free`, y los métodos `addFunction`, `removeFunction`, `stringToUTF8`,
   `UTF8ToString`, `lengthBytesUTF8`, `HEAP*` y `FS`.

Decisiones importantes:

- **Sin pthreads.** ngspice compartido usa un hilo para `bg_run`; aquí no hay hilos y el worker usa el comando
  síncrono `run`. El límite de 5 s lo impone el hilo principal terminando el worker.
- **Sin XSPICE ni OSDI.** Sus modelos (`.cm`, `.osdi`) se cargan con `dlopen()`, que no existe en este módulo.
- **spinit mínimo.** El archivo `spinit` de esta carpeta se incrusta en el sistema de archivos en memoria, en
  `/ngspice/share/ngspice/scripts/spinit`, donde ngspice lo busca. Define los alias habituales y
  `set no_mem_check`: sin `/proc/meminfo`, ngspice creería que no hay memoria y advertiría en cada `.tran`.
- **setjmp/longjmp.** ngspice vuelve de los errores fatales con `longjmp`; el modo por omisión de Emscripten
  alcanza porque compilación y enlace lo usan por igual.

## Parches

Hay dos tipos de archivo en `patches/`:

- `00-sin-xspice-rshunt.patch` se aplica siempre: ngspice-47 no compila sin XSPICE porque `cktsopt.c` usa
  `OPT_ENH_RSHUNT`, que sólo se declara con XSPICE. El parche lo declara también sin XSPICE.
- `01-safe-exit.patch.example` es un ejemplo que **no** se aplica: intercepta los errores fatales en
  `shared_exit()` (sin la espera activa de `usleep()` y con un mensaje propio). Para activarlo, renombrarlo a
  `01-safe-exit.patch` y volver a ejecutar `build.sh`. Su encabezado explica cómo escribir un parche propio.

Para crear un parche: extraer el tarball en dos carpetas `a/` y `b/`, editar `b/` y generar
`diff -u a/src/archivo.c b/src/archivo.c > patches/NN-descripcion.patch`. El texto previo a la primera línea `---`
se ignora, así que puede llevar una explicación.

## Tamaños

Compilación con emsdk 7.0.3 y ngspice 47:

| Archivo | Tamaño | Con gzip -9 | Con brotli -q 11 |
| --- | --- | --- | --- |
| `ngspice.wasm` | 4 878 190 B (4,7 MiB) | 1 630 051 B (1,6 MiB) | 1 085 646 B (1,0 MiB) |
| `ngspice.js` | 76 512 B (75 KiB) | 20 957 B (20 KiB) | — |

GitHub Pages sirve los `.wasm` comprimidos con gzip. El navegador descarga el motor sólo cuando el usuario pulsa
**Simular** por primera vez.

## Prueba de humo

`test/node-smoke.mjs` carga `ngspice.js` y `spice-core.js` (la misma lógica que usa el worker del navegador) y
verifica resultados numéricos: un divisor de tensión en `.op` (V(2) = 5 V con error menor que 1e-9), la carga de
un RC en `.tran` contra \(1 - e^{-t/\tau}\), la transferencia de un pasabajos en `.ac`, un barrido `.dc`, errores
de sintaxis y la recuperación del motor después de un `quit`.

```bash
node wasm-build/test/node-smoke.mjs
```

Sin Node instalado, con Docker (en Git Bash, anteponer `MSYS_NO_PATHCONV=1` y usar una ruta `C:/...`):

```bash
docker run --rm -v "$PWD:/work:ro" -w /work node:24.22.2-bookworm-slim node wasm-build/test/node-smoke.mjs
```

## Uso desde JavaScript

```js
import createNgspice from './ngspice.js';
import { NgspiceSession } from './spice-core.js';

const sesion = await NgspiceSession.create(createNgspice);
const r = sesion.run('divisor\nV1 1 0 10\nR1 1 2 1k\nR2 2 0 1k\n.op\n.end');
// r = { ok, plot: 'op1', analysis: 'op', vectors: [{ name, type, unit, length, real | complex }],
//       logs, errors, warnings, elapsedMs }
```

En el navegador se usa a través de `spice-client.js` (worker compartido, límite de 5 s) y `spice-embed.js`.
