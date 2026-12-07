// Verifica los capítulos en Markdown: que cada fórmula compile con KaTeX y que cada imagen exista.
//
// Uso (desde la raíz del proyecto): node tools/check_markdown.mjs docs/libro/cap03-*.md ...
// Sin Node instalado: tools/check_markdown.sh docs/libro/cap03-*.md (lo corre en Docker).
// Sale con código 1 si encuentra algún error y lista cada uno como archivo:línea.

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const katex = require("katex");

let errors = 0;

function report(file, line, message) {
  errors += 1;
  console.log(`${file}:${line}: ${message}`);
}

function lineOf(text, index) {
  return text.slice(0, index).split("\n").length;
}

function checkFile(file) {
  const raw = fs.readFileSync(file, "utf8");
  // Bloques de código (incluido mermaid) no llevan fórmulas: se blanquean conservando los saltos de línea.
  const text = raw.replace(/^(```|~~~)[^\n]*\n[\s\S]*?^\1[ \t]*$/gm, (m) => m.replace(/[^\n]/g, " "));
  let count = 0;
  const display = /\$\$([\s\S]+?)\$\$/g;
  let rest = text;
  for (const m of text.matchAll(display)) {
    count += 1;
    try {
      katex.renderToString(m[1], { displayMode: true, throwOnError: true, strict: "ignore" });
    } catch (e) {
      report(file, lineOf(text, m.index), `KaTeX (display): ${e.message.split("\n")[0]}`);
    }
    // Separador de filas con una sola barra: KaTeX no lo marca como error, pero junta las filas en un renglón.
    if (/\\begin\{/.test(m[1])) {
      m[0].split("\n").forEach((renglon, k) => {
        if (/(^|[^\\])\\[ \t]*$/.test(renglon)) {
          report(file, lineOf(text, m.index) + k, "fila terminada en una sola \\ (¿falta la segunda barra de \\\\?)");
        }
      });
    }
    rest =rest.slice(0, m.index) + m[0].replace(/[^\n]/g, " ") + rest.slice(m.index + m[0].length);
  }
  // Fórmulas en línea: $...$ en una sola línea, sin $ escapado.
  const inline = /(?<![\\$])\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\$)/g;
  for (const m of rest.matchAll(inline)) {
    count += 1;
    try {
      katex.renderToString(m[1], { displayMode: false, throwOnError: true, strict: "ignore" });
    } catch (e) {
      report(file, lineOf(rest, m.index), `KaTeX (en línea): ${e.message.split("\n")[0]}`);
    }
  }
  const unbalanced = rest.replace(inline, "").match(/(?<!\\)\$/g);
  if (unbalanced) {
    report(file, 0, `${unbalanced.length} signo(s) $ sin pareja (fuera de fórmulas cerradas)`);
  }
  let images = 0;
  for (const m of text.matchAll(/!\[[^\]]*\]\(([^)\s]+)[^)]*\)/g)) {
    images += 1;
    const target = path.join(path.dirname(file), decodeURI(m[1]));
    if (!fs.existsSync(target)) {
      report(file, lineOf(text, m.index), `imagen inexistente: ${m[1]}`);
    }
  }
  console.log(`${file}: ${count} fórmulas, ${images} imágenes`);
}

const files = process.argv.slice(2);
if (files.length === 0) {
  console.error("Uso: node tools/check_markdown.mjs <archivo.md> ...");
  process.exit(2);
}
files.forEach(checkFile);
console.log(errors === 0 ? "OK" : `${errors} error(es)`);
process.exit(errors === 0 ? 0 : 1);
