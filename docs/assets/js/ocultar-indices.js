// Dos botones en el encabezado que ocultan o muestran los costados de la página: el de la izquierda, el índice del
// curso (la navegación); el de la derecha, el índice de la página. Al ocultar un costado, el texto toma su ancho.
// La elección se guarda en localStorage, así que vale en todas las páginas del sitio.
//
// Material muestra la navegación desde 76.25em y el índice de la página desde 60em; por debajo, cada costado ya es
// un cajón desplegable, así que docs/assets/stylesheets/ocultar-indices.css muestra cada botón sólo donde su costado
// existe. Adaptado del curso power-grid-topology-optimization-course (javascripts/sidebar-toggle.js).
(function () {
  'use strict';

  const COSTADOS = {
    izquierda: {
      barra: '.md-sidebar--primary',
      nombre: 'el índice del curso',
      clave: 'fce-ocultar-izquierda',
      // page-layout-sidebar-left, de Material Design Icons (Apache 2.0), como lo trae mkdocs-material
      trazo: 'M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2m0 6v8h4V8z',
    },
    derecha: {
      barra: '.md-sidebar--secondary',
      nombre: 'el índice de la página',
      clave: 'fce-ocultar-derecha',
      // page-layout-sidebar-right
      trazo: 'M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2m8 6v8h4V8z',
    },
  };

  function guardado(clave) {
    try {
      return window.localStorage.getItem(clave) === '1';
    } catch (e) {
      return false; // almacenamiento bloqueado: cada página empieza con los dos costados visibles
    }
  }

  function guardar(clave, oculto) {
    try {
      window.localStorage.setItem(clave, oculto ? '1' : '0');
    } catch (e) {
      // almacenamiento bloqueado: la elección dura hasta la página siguiente
    }
  }

  function aplicar(costado, oculto, boton) {
    document.body.classList.toggle(`fce-ocultar-${costado}`, oculto);
    if (boton) {
      boton.title = `${oculto ? 'Mostrar' : 'Ocultar'} ${COSTADOS[costado].nombre}`;
      boton.setAttribute('aria-label', boton.title);
      boton.setAttribute('aria-pressed', String(oculto));
    }
  }

  function crearBoton(costado) {
    const boton = document.createElement('button');
    boton.type = 'button';
    boton.className = `md-header__button md-icon fce-ocultar-indice fce-ocultar-indice--${costado}`;
    boton.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true"><path d="${COSTADOS[costado].trazo}"/></svg>`;
    boton.addEventListener('click', () => {
      const oculto = !document.body.classList.contains(`fce-ocultar-${costado}`);
      guardar(COSTADOS[costado].clave, oculto);
      aplicar(costado, oculto, boton);
    });
    return boton;
  }

  function tieneContenido(selector) {
    const barra = document.querySelector(selector);
    return Boolean(barra && !barra.hidden && barra.querySelector('.md-nav__link'));
  }

  function iniciar() {
    const encabezado = document.querySelector('.md-header__inner');
    if (!encabezado || encabezado.querySelector('.fce-ocultar-indice')) return;

    const izquierda = crearBoton('izquierda');
    encabezado.insertBefore(izquierda, encabezado.querySelector('.md-header__title'));

    const derecha = crearBoton('derecha');
    // justo a la izquierda del selector claro/oscuro; sin él, a la izquierda del botón de búsqueda
    const ancla = encabezado.querySelector('.md-header__option') || encabezado.querySelector('label[for="__search"]');
    encabezado.insertBefore(derecha, ancla);

    for (const [costado, boton] of [['izquierda', izquierda], ['derecha', derecha]]) {
      // una página sin índice (o sin navegación) no lleva el botón correspondiente
      boton.hidden = !tieneContenido(COSTADOS[costado].barra);
      aplicar(costado, guardado(COSTADOS[costado].clave), boton);
    }
  }

  // mkdocs carga extra_javascript al final de <body>, con el encabezado y los costados ya leídos: poner las clases
  // ahora, antes de la primera pintura, evita que un costado oculto aparezca un instante en cada página.
  if (document.querySelector('.md-header__inner')) {
    iniciar();
  } else {
    document.addEventListener('DOMContentLoaded', iniciar);
  }
})();
