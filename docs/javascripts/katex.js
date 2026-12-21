// Renderizado de fórmulas con KaTeX para pymdownx.arithmatex (modo generic).
//
// arithmatex deja las fórmulas en elementos con la clase "arithmatex",
// delimitadas con \( ... \) (en línea) y \[ ... \] (en bloque). Este script
// las renderiza con la extensión auto-render de KaTeX.
//
// Las versiones de KaTeX (katex.min.js, katex.min.css y contrib/auto-render)
// están fijadas en mkdocs.yml; este archivo debe cargarse después de ellas.
//
// Funciona en los dos modos de Material for MkDocs:
// - con navigation.instant, document$ emite en cada página nueva;
// - sin navigation.instant (el sitio destino no lo usa porque print-site no
//   lo admite), document$ no existe y se renderiza al cargar la página.
// KaTeX reemplaza el texto fuente por HTML, así que volver a ejecutar sobre una
// página ya renderizada no duplica nada: los delimitadores ya no están.

(function () {
  'use strict';

  function renderMath(root) {
    if (typeof window.renderMathInElement !== 'function') return;
    var nodes = (root || document).querySelectorAll('.arithmatex');
    for (var i = 0; i < nodes.length; i += 1) {
      window.renderMathInElement(nodes[i], {
        delimiters: [
          { left: '\\(', right: '\\)', display: false },
          { left: '\\[', right: '\\]', display: true },
        ],
        throwOnError: false,
      });
    }
  }

  // Para el contenido que llega después de cargar la página (las cajas diferidas, docs/assets/js/cajas-diferidas.js).
  window.renderArithmatex = renderMath;

  if (typeof window.document$ !== 'undefined' && typeof window.document$.subscribe === 'function') {
    window.document$.subscribe(function () {
      renderMath(document);
    });
  } else if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      renderMath(document);
    });
  } else {
    renderMath(document);
  }
})();
