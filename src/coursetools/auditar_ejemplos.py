"""Cada ejemplo y ejercicio tiene su figura, su desarrollo paso a paso y su caja de código.

Hay cuatro clases de ítems:

- «ejemplo N.M»: un ejemplo del libro en los apuntes (`### Ejemplo N.M del libro: …`);
- «práctica N.M»: un problema de práctica del libro en los apuntes (`#### Problema de práctica N.M: …`, después de
  su ejemplo);
- «propio N.k»: un ejemplo propio de un mazo, desarrollado en los apuntes (`### Ejemplo propio N.k: …`);
- «N.M»: un problema de fin de capítulo, en su página de respuestas (`<div class="problema" id="pN-M">`), con su
  desarrollo en src/course/respuestas/capNN/desarrollo/problema_N_M.md.

El inventario de cada capítulo, src/course/apuntes/capNN/inventario.json (las tres primeras clases) y
src/course/respuestas/capNN/inventario.json (los problemas), da el veredicto de cada ítem:

    {"ejemplo 3.1": {"circuito": true, "spice": true, "motivo": ""}, …}

circuito: hay dos o más elementos conectados, o una fuente con una carga, con valores para calcular; spice: ngspice
puede calcular lo que se pide (cd, ca, transitorio). Un veredicto null es un ítem todavía no revisado: se cuenta,
pero no se exige nada, ni siquiera que ya esté en las páginas (los problemas de práctica se agregan de a un
capítulo). Con veredicto, se exige:

- el desarrollo: al menos tres párrafos rotulados (`*Planteo.*` o `**Planteo.**`, `*Ecuaciones.*`, …), uno de ellos
  de verificación (un rótulo con «verificación», «comprobación», «control» o «validación»);
- la caja de código con Python y Octave, y con SPICE si spice es true;
- una figura (del libro o un esquema propio) si circuito es true: en los apuntes, una imagen fig-… o esquema-… en la
  sección; en las respuestas, una entrada en figuras.json (figuras del libro) o en esquemas.json (esquemas propios).

Cada ítem de las páginas tiene que estar en el inventario de su capítulo. Los ejemplos propios que los apuntes
todavía titulan sin número (`### Ejemplo: <tema>`) se cuentan aparte, para renombrarlos al completar el capítulo.

Uso (desde la raíz del repo): uv run --frozen python -I -X utf8 -m coursetools.auditar_ejemplos [capNN ...]
"""

import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import TypedDict

RAIZ = Path(__file__).resolve().parents[2]
# Los encabezados de los ítems de los apuntes: (clase, patrón). Un ítem puede tener más de una sección (el ejemplo
# 7.18 tiene la suya y otra «en ngspice»): se juntan.
ENCABEZADOS = (
    ('ejemplo', re.compile(r'^### Ejemplo (?P<n>[0-9A-Z]+\.\d+) del libro\b')),
    ('práctica', re.compile(r'^#### Problema de práctica (?P<n>[0-9A-Z]+\.\d+)\b')),
    ('propio', re.compile(r'^### Ejemplo propio (?P<n>[0-9A-Z]+\.\d+)\b')),
)
ENCABEZADO = re.compile(r'^(#{1,4}) ')
# Un ejemplo propio con el título de antes, sin número.
SIN_NUMERO = re.compile(r'^### Ejemplo: ', re.M)
# Un párrafo rotulado empieza con el rótulo en cursiva o en negrita: «*Planteo.*», «**Planteo.**».
PASO = re.compile(r'^(?P<marca>\*\*?)(?P<rotulo>[^*\n]+?)\.(?P=marca)(?:\s|$)', re.M)
# El rótulo del paso que comprueba el resultado: «Verificación», «Comprobación con …», «Norton y verificación».
CONTROL = re.compile(r'verific|comprob|control|valid', re.I)
FIGURA = re.compile(r'(?:fig-|esquema-)[\w.-]+\.png')
CAJA = re.compile(r'^\?\?\? example "Código del [^"]*"\n(?P<cuerpo>(?:\n|    .*\n?)*)', re.M)
PESTANAS = {'spice': '=== "SPICE', 'python': '=== "Python"', 'octave': '=== "Octave"'}
PROBLEMA = re.compile(r'<div class="problema" id="p(?P<cap>\w+)-(?P<num>\d+)" markdown>')


class Veredicto(TypedDict):
    """El veredicto de un ítem en el inventario de su capítulo."""

    circuito: bool | None
    spice: bool | None
    motivo: str


@dataclass
class Resultado:
    """Lo que le falta a un ítem; vacío si está completo o todavía no tiene veredicto."""

    capitulo: str
    clave: str
    decidido: bool
    faltas: list[str] = field(default_factory=list)


def pasos(texto: str) -> list[str]:
    """Los rótulos de los párrafos rotulados del texto («Planteo», «Ecuaciones», …)."""
    return [m['rotulo'] for m in PASO.finditer(texto)]


def falta_desarrollo(texto: str) -> str:
    """Qué le falta al desarrollo paso a paso, o '' si lo tiene."""
    rotulos = pasos(texto)
    if len(rotulos) < 3:
        return f'desarrollo: {len(rotulos)} pasos rotulados (hacen falta 3)'
    if not any(CONTROL.search(r) for r in rotulos):
        return 'desarrollo: sin un paso de verificación o comprobación'
    return ''


def pestanas(texto: str) -> set[str]:
    """Las pestañas (spice, python, octave) de las cajas «Código del …» del texto."""
    cuerpos = ''.join(m['cuerpo'] for m in CAJA.finditer(texto))
    return {k for k, marca in PESTANAS.items() if marca in cuerpos}


def secciones_de_apuntes(texto: str) -> dict[str, str]:
    """El texto de cada ítem de una página de apuntes, por clave («ejemplo 3.1», «práctica 3.1», «propio 3.2»).

    La sección de un ítem va de su encabezado al siguiente de nivel 1 a 4: un problema de práctica (####) cierra la
    sección de su ejemplo.
    """
    secciones: dict[str, str] = {}
    actual: str | None = None
    for linea in texto.splitlines(keepends=True):
        if ENCABEZADO.match(linea):
            actual = None
            for clase, patron in ENCABEZADOS:
                m = patron.match(linea)
                if m:
                    actual = f'{clase} {m["n"]}'
                    secciones.setdefault(actual, '')
        if actual:
            secciones[actual] += linea
    return secciones


def cargar_inventario(ruta: Path) -> dict[str, Veredicto]:
    """El inventario de una parte de un capítulo; vacío si no existe."""
    if not ruta.exists():
        return {}
    inventario: dict[str, Veredicto] = json.loads(ruta.read_text(encoding='utf-8'))
    return inventario


def faltas_del_veredicto(v: Veredicto) -> list[str]:
    """Un veredicto incoherente: spice sin circuito, o un circuito sin SPICE y sin motivo."""
    if v['circuito'] is None or v['spice'] is None:
        return ['veredicto a medias: circuito y spice van juntos'] if v['circuito'] != v['spice'] else []
    faltas = []
    if v['spice'] and not v['circuito']:
        faltas.append('veredicto: spice sin circuito')
    if v['circuito'] and not v['spice'] and not v['motivo'].strip():
        faltas.append('veredicto: circuito sin SPICE y sin motivo')
    return faltas


def auditar_apuntes(raiz: Path, capitulo: str) -> list[Resultado]:
    """Los ítems de los apuntes de un capítulo (capNN o apX) contra su inventario."""
    paginas = sorted((raiz / 'docs' / 'apuntes').glob(f'{capitulo}-*.md'))
    secciones: dict[str, str] = {}
    for pagina in paginas:
        for clave, texto in secciones_de_apuntes(pagina.read_text(encoding='utf-8')).items():
            secciones[clave] = secciones.get(clave, '') + texto
    inventario = cargar_inventario(raiz / 'src' / 'course' / 'apuntes' / capitulo / 'inventario.json')
    resultados = [
        Resultado(capitulo, clave, False, ['no está en el inventario'])
        for clave in sorted(secciones.keys() - inventario.keys())
    ]
    for clave, v in inventario.items():
        r = Resultado(capitulo, clave, v['circuito'] is not None, faltas_del_veredicto(v))
        texto = secciones.get(clave)
        if not r.decidido:
            pass
        elif texto is None:
            r.faltas.append('no está en los apuntes')
        else:
            tabs = pestanas(texto)
            r.faltas += [falta_desarrollo(texto)]
            r.faltas += [f'caja: sin {k}' for k in ('python', 'octave') if k not in tabs]
            if v['spice'] and 'spice' not in tabs:
                r.faltas.append('caja: sin spice')
            if v['circuito'] and not FIGURA.search(texto):
                r.faltas.append('sin figura del circuito')
        r.faltas = [f for f in r.faltas if f]
        resultados.append(r)
    return resultados


def auditar_respuestas(raiz: Path, capitulo: str) -> list[Resultado]:
    """Los problemas de un capítulo (capNN) contra su inventario."""
    base = raiz / 'src' / 'course' / 'respuestas' / capitulo
    paginas = sorted((raiz / 'docs' / 'respuestas').glob(f'{capitulo}-*.md'))
    en_pagina = {
        f'{int(m["cap"])}.{m["num"]}' for p in paginas for m in PROBLEMA.finditer(p.read_text(encoding='utf-8'))
    }
    inventario = cargar_inventario(base / 'inventario.json')
    con_figura = {
        numero
        for nombre in ('figuras.json', 'esquemas.json')
        if (base / nombre).exists()
        for numero, lista in json.loads((base / nombre).read_text(encoding='utf-8')).items()
        if lista
    }
    resultados = [
        Resultado(capitulo, clave, False, ['no está en el inventario'])
        for clave in sorted(en_pagina - inventario.keys())
    ]
    for clave, v in inventario.items():
        r = Resultado(capitulo, clave, v['circuito'] is not None, faltas_del_veredicto(v))
        nombre = 'problema_' + clave.replace('.', '_')
        if not r.decidido:
            pass
        elif clave not in en_pagina:
            r.faltas.append('no está en la página de respuestas')
        else:
            desarrollo = base / 'desarrollo' / f'{nombre}.md'
            if desarrollo.exists():
                r.faltas.append(falta_desarrollo(desarrollo.read_text(encoding='utf-8')))
            else:
                r.faltas.append(f'sin desarrollo ({desarrollo.relative_to(raiz).as_posix()})')
            extensiones = ['py', 'm'] + (['cir'] if v['spice'] else [])
            r.faltas += [
                f'caja: sin {nombre}.{e}' for e in extensiones if not (base / 'problemas' / f'{nombre}.{e}').exists()
            ]
            if v['circuito'] and clave not in con_figura:
                r.faltas.append('sin figura del circuito (figuras.json o esquemas.json)')
        r.faltas = [f for f in r.faltas if f]
        resultados.append(r)
    return resultados


def capitulos(raiz: Path = RAIZ) -> list[str]:
    """Los capítulos con material: capNN y apX de los apuntes."""
    return sorted(
        p.name for p in (raiz / 'src' / 'course' / 'apuntes').iterdir() if re.fullmatch(r'cap\d\d|ap[A-Z]', p.name)
    )


def auditar(raiz: Path = RAIZ, pedidos: list[str] | None = None) -> list[Resultado]:
    """Todos los ítems de los capítulos pedidos (todos si no se pide ninguno)."""
    resultados: list[Resultado] = []
    for capitulo in pedidos or capitulos(raiz):
        resultados += auditar_apuntes(raiz, capitulo)
        if (raiz / 'src' / 'course' / 'respuestas' / capitulo).is_dir():
            resultados += auditar_respuestas(raiz, capitulo)
    return resultados


def sin_numerar(raiz: Path = RAIZ, pedidos: list[str] | None = None) -> dict[str, int]:
    """Cuántos ejemplos propios titulados sin número («### Ejemplo: …») quedan en los apuntes de cada capítulo."""
    cuenta: dict[str, int] = {}
    for capitulo in pedidos or capitulos(raiz):
        n = sum(
            len(SIN_NUMERO.findall(p.read_text(encoding='utf-8')))
            for p in (raiz / 'docs' / 'apuntes').glob(f'{capitulo}-*.md')
        )
        if n:
            cuenta[capitulo] = n
    return cuenta


def clase(r: Resultado) -> str:
    """La clase del ítem: ejemplo, práctica, propio o problema."""
    return r.clave.split()[0] if ' ' in r.clave else 'problema'


def main(argv: list[str] | None = None) -> int:
    """Imprime cuántos ítems hay por clase, con veredicto y completos, y lo que falta; 1 si a alguno le falta algo.

    Las faltas son las de los ítems con veredicto, y los ítems de las páginas que no están en el inventario.
    """
    pedidos = argv if argv is not None else sys.argv[1:]
    resultados = auditar(RAIZ, pedidos or None)
    total: Counter[tuple[str, str]] = Counter()
    for r in resultados:
        total[clase(r), 'ítems'] += 1
        total[clase(r), 'con veredicto'] += r.decidido
        total[clase(r), 'completos'] += r.decidido and not r.faltas
    for nombre in ('ejemplo', 'práctica', 'propio', 'problema'):
        print(
            f'{nombre:<9} {total[nombre, "ítems"]:>5} ítems, {total[nombre, "con veredicto"]:>5} con veredicto, '
            f'{total[nombre, "completos"]:>5} completos'
        )
    viejos = sin_numerar(RAIZ, pedidos or None)
    if viejos:
        print(f'propios sin numerar («### Ejemplo: …», a renombrar «Ejemplo propio N.k»): {sum(viejos.values())}')
    con_faltas = [r for r in resultados if r.faltas]
    for r in con_faltas:
        print(f'{r.capitulo} {r.clave}: ' + '; '.join(r.faltas))
    return 1 if con_faltas else 0


if __name__ == '__main__':
    sys.exit(main())
