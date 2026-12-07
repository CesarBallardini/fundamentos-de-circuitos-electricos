# ngspice de línea de comandos (paquete de Debian), para verificar las netlists de los ejercicios.
# Construcción: docker build -t fundamentos/ngspice-cli tools/ngspice-cli
FROM debian:trixie-slim
RUN apt-get update \
 && apt-get install -y --no-install-recommends ngspice \
 && rm -rf /var/lib/apt/lists/*
WORKDIR /w
ENTRYPOINT ["ngspice", "-b"]
