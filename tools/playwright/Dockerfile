# Navegadores para verificar las diapositivas (slides/_site) en tamaños de teléfono, tableta y portátil.
# La imagen oficial de Playwright para Linux, fijada por digest, más el paquete npm de la misma versión.
# Imagen: fundamentos/playwright (make playwright-image). Uso: make slides-check.
FROM mcr.microsoft.com/playwright:v1.65.2-noble@sha256:d25b33f3d4d72b7cdc149823ebe8ced8df5d9cd2ceb543cfc92e1bfac071d2e5

WORKDIR /opt/check
RUN npm init -y >/dev/null \
 && npm install --no-audit --no-fund --save-exact playwright@1.65.2 \
 && npm cache clean --force
ENV NODE_PATH=/opt/check/node_modules
