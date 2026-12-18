// Texto que escribió un programa en la salida de «Ejecutar» (docs/assets/js/run-embed.js), que muestra con KaTeX lo
// que va entre signos $: cada fórmula vuelve a ser `$fuente$`, con la fuente que KaTeX guarda en su anotación.
//
// Corre dentro del navegador: Playwright la instala en cada página y en cada consola de Octave con addInitScript,
// como window.textoOriginal (tools/check_ejecutar.mjs y tests/js/run_embed.test.mjs).
export function instalarTextoOriginal() {
  window.textoOriginal = (o) => {
    const c = o.cloneNode(true);
    for (const k of c.querySelectorAll('.katex')) k.replaceWith(`$${k.querySelector('annotation').textContent}$`);
    return c.textContent;
  };
}
