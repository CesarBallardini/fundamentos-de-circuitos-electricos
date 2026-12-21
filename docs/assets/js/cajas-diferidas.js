// Cajas «Código del …» y «Desarrollo del …» que se cargan al abrirlas.
//
// El hook coursetools.hooks.cajas_diferidas saca el contenido de cada caja a cajas/<nombre>.html, junto a la
// página, y deja en la caja sólo un enlace a ese archivo (<p class="caja-diferida">). Al abrir la caja, este
// módulo trae el archivo,
// pone su contenido en la caja y prepara lo que Material y los otros módulos preparan al cargar la página:
//
// - el botón de copiar de cada bloque resaltado (content.code.copy): Material lo agrega una sola vez, al cargar la
//   página, pero el clic lo atiende en todo el documento, así que basta con el mismo botón;
// - la raya bajo la pestaña elegida (pymdownx.tabbed con alternate_style), que Material dibuja con
//   --md-indicator-x y --md-indicator-width;
// - las pestañas enlazadas (content.tabs.link): la última pestaña elegida (SPICE, Python u Octave) se elige también
//   en las cajas que se abren después y en las que ya están abiertas;
// - el simulador de las netlists (spice-embed.js) y «Ejecutar» de Python y Octave (run-embed.js);
// - las fórmulas, con el mismo KaTeX de la página (window.renderArithmatex, de javascripts/katex.js): el desarrollo
//   de una respuesta las trae, y en el HTML del archivo todavía son texto.
//
// Si el archivo no llega, la caja muestra el aviso y el enlace, y vuelve a intentarlo al abrirla otra vez.
// Funciona con navigation.instant (document$) y con cargas normales.

import { initRunEmbeds } from './run-embed.js';
import { initSpiceEmbeds } from './spice-embed.js';

const PENDIENTE = ':scope > p.caja-diferida';
let etiquetaElegida = null;
let siguienteId = 0;

function cajaPendiente(details) {
  return details.matches('details') && details.querySelector(PENDIENTE);
}

function botonesDeCopiar(raiz) {
  const modelo = document.querySelector('.md-code__button[data-md-type="copy"]');
  const titulo = modelo ? modelo.title : 'Copiar al portapapeles';
  for (const code of raiz.querySelectorAll('.highlight pre > code')) {
    const pre = code.parentElement;
    if (pre.querySelector(':scope > .md-code__nav')) continue;
    siguienteId += 1;
    pre.id = `__code_caja_${siguienteId}`;
    const nav = document.createElement('nav');
    nav.className = 'md-code__nav';
    const boton = document.createElement('button');
    boton.className = 'md-code__button';
    boton.title = titulo;
    boton.dataset.clipboardTarget = `#${pre.id} > code`;
    boton.dataset.mdType = 'copy';
    nav.append(boton);
    pre.insertBefore(nav, code);
  }
}

function etiquetaDe(input) {
  const label = input.closest('.tabbed-set').querySelector(`:scope > .tabbed-labels > label[for="${input.id}"]`);
  return label ? label.textContent.trim() : null;
}

function marcarPestana(set) {
  const elegida = set.querySelector(':scope > input:checked');
  const label = elegida && set.querySelector(`:scope > .tabbed-labels > label[for="${elegida.id}"]`);
  if (!label) return;
  const labels = label.parentElement;
  labels.style.setProperty('--md-indicator-x', `${label.offsetLeft}px`);
  labels.style.setProperty('--md-indicator-width', `${label.offsetWidth}px`);
}

function elegirEtiqueta(set, texto) {
  for (const input of set.querySelectorAll(':scope > input')) {
    if (etiquetaDe(input) === texto) {
      input.checked = true;
      break;
    }
  }
  marcarPestana(set);
}

function setsCargados() {
  return document.querySelectorAll('details[data-caja-diferida="lista"] .tabbed-set');
}

function prepararPestanas(raiz) {
  for (const set of raiz.querySelectorAll('.tabbed-set')) {
    if (etiquetaElegida) elegirEtiqueta(set, etiquetaElegida);
    else marcarPestana(set);
    set.addEventListener('change', (ev) => {
      if (ev.target.parentElement !== set || !ev.target.matches('input')) return;
      etiquetaElegida = etiquetaDe(ev.target);
      for (const otro of setsCargados()) elegirEtiqueta(otro, etiquetaElegida);
    });
  }
}

async function cargar(details) {
  const marcador = cajaPendiente(details);
  if (!marcador || details.dataset.cajaDiferida === 'cargando') return;
  details.dataset.cajaDiferida = 'cargando';
  const enlace = marcador.querySelector('a');
  const original = marcador.innerHTML;
  const que = /^\s*Desarrollo/.test(details.querySelector('summary')?.textContent ?? '') ? 'el desarrollo' : 'el código';
  marcador.textContent = `Cargando ${que}…`;
  try {
    const respuesta = await fetch(enlace.href);
    if (!respuesta.ok) throw new Error(`HTTP ${respuesta.status}`);
    const cuerpo = new DOMParser().parseFromString(await respuesta.text(), 'text/html').body;
    const fragmento = document.createDocumentFragment();
    fragmento.append(...cuerpo.childNodes);
    marcador.replaceWith(fragmento);
    details.dataset.cajaDiferida = 'lista';
    botonesDeCopiar(details);
    prepararPestanas(details);
    initSpiceEmbeds(details);
    initRunEmbeds(details);
    if (typeof window.renderArithmatex === 'function') window.renderArithmatex(details);
  } catch (error) {
    marcador.innerHTML = original;
    marcador.prepend(`No se pudo cargar ${que} (${error.message}). `);
    delete details.dataset.cajaDiferida;
  }
}

function cargarAbiertas(raiz = document) {
  for (const marcador of raiz.querySelectorAll('details[open] > p.caja-diferida')) cargar(marcador.parentElement);
}

// toggle no sube por el árbol: se escucha en la fase de captura.
document.addEventListener(
  'toggle',
  (ev) => {
    const details = ev.target;
    if (!details.open) return;
    if (cajaPendiente(details)) cargar(details);
    // Una caja cerrada no tiene medidas: la raya de sus pestañas se ubica al abrirla.
    else if (details.dataset.cajaDiferida === 'lista') details.querySelectorAll('.tabbed-set').forEach(marcarPestana);
  },
  true,
);

// Una pestaña elegida en cualquier bloque (también fuera de las cajas) es la que se elige en las cajas.
document.addEventListener('click', (ev) => {
  const label = ev.target.closest('.tabbed-labels > label');
  if (label) etiquetaElegida = label.textContent.trim();
});

function boot() {
  cargarAbiertas();
  const doc$ = window.document$;
  if (doc$ && typeof doc$.subscribe === 'function' && !window.__cajasDiferidasSubscribed) {
    window.__cajasDiferidasSubscribed = true;
    doc$.subscribe(() => cargarAbiertas());
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', boot, { once: true });
} else {
  boot();
}
