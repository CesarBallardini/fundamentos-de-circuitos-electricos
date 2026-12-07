# Quarto para las diapositivas (slides/): la imagen oficial, fijada por digest, más el navegador sin interfaz que
# Quarto usa para convertir los diagramas Mermaid en imágenes al generar el .pptx.
# Imagen: fundamentos/quarto (make quarto-image).
FROM ghcr.io/quarto-dev/quarto:1.10.20@sha256:f3bf09558036c4f9995a8d90fe76a11eca58a58e279cd4da5ce07b7cf1028d11

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 \
      libxfixes3 libxrandr2 libgbm1 libasound2 libpango-1.0-0 libcairo2 fonts-dejavu-core \
 && rm -rf /var/lib/apt/lists/* \
 && quarto install chrome-headless-shell --no-prompt
