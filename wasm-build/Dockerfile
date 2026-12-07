# Compila ngspice como biblioteca compartida (--with-ngshared) a WebAssembly y
# produce un módulo ES6 (ngspice.js + ngspice.wasm) para usar desde un Web
# Worker o desde Node.
#
# Uso (lo hace build.sh):
#   docker build --target artifacts --output type=local,dest=<carpeta> wasm-build
#
# Versiones fijas: subirlas a propósito, junto con NGSPICE_SHA256 y
# verificando que los parches de patches/ sigan aplicando.

# emsdk 7.0.3 (emcc 7.0.3, node 24). El digest fija la imagen exacta.
ARG EMSDK_IMAGE=emscripten/emsdk:7.0.3@sha256:703408bd4840c3e2be1a774b7887bd2f70371e4be59c797a3de04e5e09144a11

FROM ${EMSDK_IMAGE} AS build

# ngspice 47, la última versión estable publicada en SourceForge. El sha256 es
# el que publica SourceForge para ese archivo (y el que se calculó al bajarlo).
ARG NGSPICE_VERSION=47
ARG NGSPICE_SHA256=894e649651f1838a14095e5a5439e7d3aa63e87ede14d283173fda4fcdef675f

WORKDIR /src
RUN curl -fsSL -o ngspice.tar.gz \
        "https://downloads.sourceforge.net/project/ngspice/ng-spice-rework/${NGSPICE_VERSION}/ngspice-${NGSPICE_VERSION}.tar.gz" \
 && echo "${NGSPICE_SHA256}  ngspice.tar.gz" | sha256sum -c - \
 && tar xzf ngspice.tar.gz \
 && rm ngspice.tar.gz \
 && mv "ngspice-${NGSPICE_VERSION}" ngspice

# Parches: se aplican todos los patches/*.patch en orden alfabético, con -p1
# desde la raíz del árbol de ngspice. Un parche que no aplica (o que aplica
# con rechazos) hace fallar la compilación. Los *.patch.example no se aplican.
COPY patches/ /src/patches/
RUN set -eu; cd /src/ngspice; \
    for p in $(find /src/patches -maxdepth 1 -type f -name '*.patch' | sort); do \
        echo "Aplicando $(basename "$p")"; \
        patch -p1 --forward --batch --no-backup-if-mismatch < "$p"; \
    done

# Configuración para compilación cruzada:
# - --host=wasm32-unknown-emscripten: el config.sub de ngspice-47 ya conoce
#   emscripten. Con ese host, libtool decide que no puede crear bibliotecas
#   compartidas (build_libtool_libs=no) y genera sólo libngspice.a.
# - --disable-xspice y --disable-osdi: los modelos de código XSPICE (.cm) y
#   los modelos OSDI (.osdi) se cargan con dlopen(), que no existe en un
#   módulo WebAssembly autónomo; además XSPICE necesita compilar y ejecutar
#   cmpp en el anfitrión.
# - --with-readline=no y --with-fftw3=no: no hay esas bibliotecas para wasm
#   (readline tampoco se usa en modo biblioteca compartida).
# - CIDER queda desactivado (es el valor por omisión).
# - --prefix=/ngspice: ngspice busca su spinit en
#   /ngspice/share/ngspice/scripts/spinit, ruta donde se incrusta abajo.
# - Sin -pthread: configure encuentra los stubs de pthread de emscripten
#   (HAVE_LIBPTHREAD), pero pthread_create nunca se llama porque el worker
#   usa el comando síncrono "run" y no "bg_run".
WORKDIR /src/ngspice/build
RUN emconfigure ../configure \
        --host=wasm32-unknown-emscripten \
        --build=x86_64-pc-linux-gnu \
        --prefix=/ngspice \
        --with-ngshared \
        --disable-debug \
        --without-x \
        --disable-openmp \
        --disable-xspice \
        --disable-osdi \
        --with-readline=no \
        --with-fftw3=no \
        CFLAGS="-O2" CXXFLAGS="-O2"

# Compilación. Con --with-ngshared, configure fija STATIC=-shared y
# src/Makefile.am fija libngspice_la_CFLAGS/LDFLAGS=-shared; libtool responde
# "cannot build a shared library" para cada objeto. Vaciar esas variables en
# la línea de make (que tiene prioridad sobre el Makefile) produce objetos
# comunes y un único archivo estático src/.libs/libngspice.a con todas las
# bibliotecas de conveniencia adentro. El .so que libtool generaría no sirve
# en emscripten: el enlace final se hace a mano con em++.
RUN emmake make -j"$(nproc)" STATIC= libngspice_la_CFLAGS= libngspice_la_LDFLAGS= \
 && ls -l src/.libs/libngspice.a

# spinit mínimo, incrustado en MEMFS (ver el comentario del propio archivo).
COPY spinit /src/spinit

# Enlace final:
# - em++ y no emcc: el modelo HICUM L2 está escrito en C++ y necesita libc++
#   (operator new/delete y __cxa_throw). Las excepciones de C++ quedan en el
#   modo por omisión de emscripten (una excepción aborta el módulo); el
#   worker detecta el abort y recrea el motor.
# - setjmp/longjmp: ngspice los usa para volver de los errores fatales
#   (shared_exit -> longjmp a ngSpice_Command/ngSpice_Circ). El soporte por
#   omisión de emscripten alcanza, siempre que compilación y enlace usen el
#   mismo modo (lo usan: ninguno pasa -fwasm-exceptions).
# - STACK_SIZE: la pila por omisión (64 KB) es chica para el analizador de
#   netlists de ngspice; 4 MB deja margen para subcircuitos anidados.
# - Las funciones exportadas se fuerzan desde el archivo estático: el enlazador
#   sólo toma los objetos alcanzables desde ellas.
RUN mkdir -p /out \
 && em++ -O2 src/.libs/libngspice.a -o /out/ngspice.js \
        -sMODULARIZE=1 \
        -sEXPORT_ES6=1 \
        -sALLOW_MEMORY_GROWTH=1 \
        -sALLOW_TABLE_GROWTH=1 \
        -sEXPORT_NAME=createNgspice \
        -sENVIRONMENT=web,worker,node \
        -sSTACK_SIZE=4MB \
        -sINITIAL_MEMORY=32MB \
        -sEXPORTED_FUNCTIONS=_ngSpice_Init,_ngSpice_Command,_ngSpice_Circ,_ngGet_Vec_Info,_ngSpice_AllVecs,_ngSpice_CurPlot,_ngSpice_AllPlots,_malloc,_free \
        -sEXPORTED_RUNTIME_METHODS=addFunction,removeFunction,stringToUTF8,UTF8ToString,lengthBytesUTF8,HEAP8,HEAPU8,HEAP16,HEAP32,HEAPU32,HEAPF64,FS \
        --embed-file /src/spinit@/ngspice/share/ngspice/scripts/spinit \
        -lm \
 && ls -l /out

# Etapa final mínima: sólo los dos archivos, para exportarlos con
# "docker build --output type=local,dest=...".
FROM scratch AS artifacts
COPY --from=build /out/ngspice.js /out/ngspice.wasm /
