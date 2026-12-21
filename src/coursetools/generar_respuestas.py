"""Genera la página de respuestas de un capítulo desde su módulo de soluciones.

Uso: python -m coursetools.generar_respuestas capNN

Lee src/course/respuestas/capNN/soluciones_capNN.py, que define:

- TITULO: el título del capítulo («Leyes básicas»);
- ARCHIVO: el nombre de la página sin extensión («cap02-leyes-basicas»);
- SECCIONES: {'2.2': range(1, 8), …}, la sección del libro de cada problema (los «Problemas de mayor extensión» con
  la clave 'Mayor extensión');
- una función problema_N_M() por problema, que devuelve {magnitud: valor, 'metodo': …, 'nota': …}. Las magnitudes
  llevan la unidad en el nombre, entre corchetes: 'i_o [A]'.

y escribe docs/respuestas/<ARCHIVO>.md con un bloque por problema, agrupados por sección: el número, la respuesta,
el método y la nota, dentro de un <div class="problema" id="pN-M"> (el ancla que enlazan otras páginas).

Si existe src/course/respuestas/capNN/figuras.json ({"2.4": ["2.68"], …}, lo escribe
coursetools.recortar_figuras_problemas), el bloque de cada problema lleva la miniatura de cada figura del libro que
usa, enlazada a la imagen completa de docs/respuestas/img/capNN/. Un problema que describe su circuito sólo con
palabras lleva un esquema propio: src/course/respuestas/capNN/esquemas.json ({"7.83": ["esquema-problema-7-83"]})
lo agrega después de las figuras del libro; la imagen, docs/respuestas/img/capNN/esquema-problema-7-83.png, la
dibuja coursetools.figures.respuestas_capNN.

Si existen los archivos sueltos del problema, src/course/respuestas/capNN/problemas/problema_N_M.{cir,py,m}, el
bloque termina con una caja plegada, «Código del problema N.M», con una pestaña por archivo (SPICE, Python, Octave)
que lo incluye con un snippet.

Si existe src/course/respuestas/capNN/desarrollo/problema_N_M.md, el desarrollo paso a paso del problema (Markdown,
sin encabezados), va antes de esa caja en otra caja plegada, «Desarrollo del problema N.M», que lo incluye con un
snippet; el hook coursetools.hooks.cajas_diferidas la carga recién al abrirla, como las de código.
"""

import cmath
import importlib.util
import json
import math
import pathlib
import re
import sys
import types
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[2]
RESERVADAS = ('metodo', 'nota')
MINIATURA_PX = 160  # ancho de la miniatura de una figura en el bloque del problema
# Pestañas de la caja de código, en orden: extensión del archivo suelto, título de la pestaña, lenguaje del bloque.
PESTANAS = (('cir', 'SPICE (Interactivo)', 'spice'), ('py', 'Python', 'python'), ('m', 'Octave', 'matlab'))

# El módulo de soluciones de un capítulo o, en las pruebas, un SimpleNamespace con los mismos nombres: los dos
# dan sus atributos (TITULO, ARCHIVO, SECCIONES, problema_N_M) sin declararlos.
type Soluciones = types.ModuleType | types.SimpleNamespace
# Un archivo suelto del problema: (pestaña, lenguaje, ruta desde la raíz del repositorio).
type Archivo = tuple[str, str, str]
# Los valores de las respuestas son números, complejos, cadenas, listas o escalares y arreglos de NumPy: se
# reconocen en tiempo de ejecución (isinstance, hasattr(valor, 'tolist')), así que van como Any.


def menos(texto: str) -> str:
    """El signo menos tipográfico (U+2212) en lugar del guion, fuera de las fórmulas."""
    return texto.replace('-', '−')


def es_fasor(valor: Any) -> bool:
    """Si el valor (o alguno de una lista) es un complejo con parte imaginaria apreciable."""
    if isinstance(valor, (list, tuple)):
        return any(es_fasor(v) for v in valor)
    if hasattr(valor, 'tolist') and not isinstance(valor, (int, float, complex)):
        return es_fasor(valor.tolist())
    return isinstance(valor, complex) and abs(valor.imag) >= 1e-12 * max(1.0, abs(valor.real))


def formatear(valor: Any) -> str:
    """Texto de una respuesta: 4 cifras significativas, fasores en forma polar, listas separadas por comas."""
    if isinstance(valor, (bool, str)):
        return str(valor)
    if isinstance(valor, complex):
        if not es_fasor(valor):
            return formatear(valor.real)
        return f'{formatear(abs(valor))}∠{menos(f"{math.degrees(cmath.phase(valor)):.2f}")}°'
    if isinstance(valor, int):
        return menos(str(valor))
    if isinstance(valor, float):
        if valor == 0:
            return '0'
        if not math.isfinite(valor):
            return str(valor)
        texto = f'{valor:.4g}'
        if 'e' in texto:
            mantisa, exponente = texto.split('e')
            return f'${mantisa}\\times 10^{{{int(exponente)}}}$'
        return menos(texto)
    if isinstance(valor, (list, tuple)):
        return ', '.join(formatear(v) for v in valor)
    if hasattr(valor, 'tolist'):  # escalares y arreglos de NumPy
        return formatear(valor.tolist())
    return str(valor)


def en_linea(texto: object) -> str:
    """El texto en un solo renglón: un salto de línea partiría el párrafo del bloque."""
    return str(texto).replace('\n', ' ')


def respuesta(resultado: dict[str, Any]) -> str:
    """Las magnitudes de un resultado como «nombre = valor», separadas por punto y coma."""
    partes = []
    for nombre, valor in resultado.items():
        if nombre in RESERVADAS:
            continue
        unidad = ''
        if nombre.endswith(']') and ' [' in nombre:
            nombre, unidad = nombre[:-1].split(' [', 1)
        # Los grados van pegados al número (20°), como en el resto de las páginas; las demás unidades, separadas.
        separador = '' if unidad == '°' else ' '
        partes.append(f'{nombre} = {formatear(valor)}{separador + unidad if unidad else ""}')
    return '; '.join(partes)


def imagen_de_figura(clave: str, figura: str) -> str:
    """Ruta de una figura, relativa a docs/respuestas/: «2.68» da img/cap02/fig-2-68.png.

    Un esquema propio, «esquema-problema-7-83», da img/cap07/esquema-problema-7-83.png.
    """
    if figura.startswith('esquema-'):
        return f'img/{clave}/{figura}.png'
    return f'img/{clave}/fig-{figura.replace(".", "-")}.png'


def ancla(numero: str) -> str:
    """El id de la fila de un problema: «2.4» da «p2-4»."""
    return 'p' + numero.replace('.', '-')


def miniaturas(clave: str, numero: str, figuras: dict[str, list[str]]) -> str:
    """Las miniaturas enlazadas de las figuras del libro que usa el problema, o '' si no usa ninguna.

    Flotan a la derecha del bloque (align=right), así el número y la respuesta quedan a la izquierda, a la vista.
    """
    partes = []
    for figura in figuras.get(numero, []):
        ruta = imagen_de_figura(clave, figura)
        # La miniatura es la imagen completa achicada: loading="lazy" la baja recién cuando se acerca a la vista.
        atributos = f'align=right width="{MINIATURA_PX}" loading="lazy"'
        alternativo = (
            f'Esquema del problema {numero}' if figura.startswith('esquema-') else f'Figura {figura} del libro'
        )
        partes.append(f'[![{alternativo}]({ruta}){{ {atributos} }}]({ruta})')
    return ' '.join(partes)


def archivos_del_problema(clave: str, numero: str) -> list[Archivo]:
    """Los archivos sueltos del problema que existen: [(pestaña, lenguaje, ruta desde la raíz)], en orden."""
    carpeta = ROOT / 'src' / 'course' / 'respuestas' / clave / 'problemas'
    base = 'problema_' + numero.replace('.', '_')
    return [
        (pestana, lenguaje, f'src/course/respuestas/{clave}/problemas/{base}.{extension}')
        for extension, pestana, lenguaje in PESTANAS
        if (carpeta / f'{base}.{extension}').exists()
    ]


def desarrollo_del_problema(clave: str, numero: str) -> str | None:
    """La ruta desde la raíz del desarrollo del problema, si existe: src/course/respuestas/cap03/desarrollo/….md."""
    ruta = f'src/course/respuestas/{clave}/desarrollo/problema_{numero.replace(".", "_")}.md'
    return ruta if (ROOT / ruta).exists() else None


def caja_de_desarrollo(numero: str, ruta: str) -> list[str]:
    """Caja plegada `??? note` que incluye el desarrollo del problema con un snippet, sangrado dentro de la caja."""
    return [f'??? note "Desarrollo del problema {numero}"', '', f'    --8<-- "{ruta}"', '']


def caja_de_codigo(titulo: str, archivos: list[Archivo]) -> list[str]:
    """Caja plegada `??? example` con una pestaña por archivo; cada pestaña incluye el suyo con un snippet.

    archivos: [(pestaña, lenguaje, ruta desde la raíz del repositorio)]. Los apuntes usan la misma forma, escrita a
    mano, para los ejemplos del libro. El bloque spice no lleva título: spice-embed.js lo reemplaza por el simulador.
    """
    lineas = [f'??? example "{titulo}"', '']
    for pestana, lenguaje, ruta in archivos:
        encabezado = '```spice' if lenguaje == 'spice' else f'```{lenguaje} title="{ruta.rsplit("/", 1)[1]}"'
        lineas += [f'    === "{pestana}"', '', f'        {encabezado}', f'        --8<-- "{ruta}"', '        ```', '']
    return lineas


def bloque(clave: str, numero: str, resultado: dict[str, Any], figuras: dict[str, list[str]]) -> list[str]:
    """Las líneas del bloque de un problema: miniaturas, número y respuesta, método y nota, desarrollo y código.

    El bloque es un <div class="problema" id="p2-4" markdown>: el id permite enlazarlo
    (cap02-leyes-basicas.md#p2-4) sin un encabezado por problema, que llenaría la tabla de contenidos.
    """
    lineas = [f'<div class="problema" id="{ancla(numero)}" markdown>', '']
    imagenes = miniaturas(clave, numero, figuras)
    if imagenes:
        lineas += [imagenes, '']
    lineas += [f'**{numero}** — {en_linea(respuesta(resultado))}', '']
    metodo = resultado.get('metodo', '')
    if resultado.get('nota'):
        metodo = f'{metodo} *Nota: {resultado["nota"]}*'
    if metodo:
        lineas += [en_linea(metodo), '']
    desarrollo = desarrollo_del_problema(clave, numero)
    if desarrollo:
        lineas += caja_de_desarrollo(numero, desarrollo)
    archivos = archivos_del_problema(clave, numero)
    if archivos:
        lineas += caja_de_codigo(f'Código del problema {numero}', archivos)
    return [*lineas, '</div>', '']


def figuras_del_capitulo(clave: str) -> dict[str, list[str]]:
    """{problema: [figuras]} de src/<clave>/figuras.json y, después, de esquemas.json; {} si no hay ninguno.

    Falla si falta la imagen de alguna figura, para no publicar una miniatura rota.
    """
    figuras: dict[str, list[str]] = {}
    for nombre in ('figuras.json', 'esquemas.json'):
        ruta = ROOT / 'src' / 'course' / 'respuestas' / clave / nombre
        if ruta.exists():
            for numero, lista in json.loads(ruta.read_text(encoding='utf-8')).items():
                figuras.setdefault(numero, []).extend(lista)
    for lista in figuras.values():
        for figura in lista:
            imagen = ROOT / 'docs' / 'respuestas' / imagen_de_figura(clave, figura)
            if not imagen.exists():
                raise FileNotFoundError(f'{imagen}: falta la imagen de la figura {figura}')
    return figuras


def pagina(modulo: Soluciones, clave: str, figuras: dict[str, list[str]] | None = None) -> str:
    """El Markdown completo de la página de respuestas; `figuras` da las figuras del libro de cada problema."""
    figuras = figuras or {}
    numero = int(clave[3:]) if clave.startswith('cap') else clave
    lineas = [
        f'# Respuestas del capítulo {numero}: {modulo.TITULO}',
        '',
        'Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de',
        f'`src/course/respuestas/{clave}/soluciones_{clave}.py` y verificadas por sus pruebas.',
        'No provienen del apéndice de respuestas del libro.',
    ]
    cuerpo = []
    hay_fasores = hay_codigo = hay_desarrollo = False
    for seccion, numeros in modulo.SECCIONES.items():
        if not seccion[0].isdigit():
            titulo = seccion
        elif ' y ' in seccion or ',' in seccion or '–' in seccion:
            titulo = f'Secciones {seccion}'
        else:
            titulo = f'Sección {seccion}'
        cuerpo += [f'## {titulo}', '']
        for n in numeros:
            resultado = getattr(modulo, f'problema_{numero}_{n}')()
            hay_fasores = hay_fasores or any(es_fasor(v) for v in resultado.values())
            hay_codigo = hay_codigo or bool(archivos_del_problema(clave, f'{numero}.{n}'))
            hay_desarrollo = hay_desarrollo or desarrollo_del_problema(clave, f'{numero}.{n}') is not None
            cuerpo += bloque(clave, f'{numero}.{n}', resultado, figuras)
    unidades = 'Las magnitudes van en unidades del SI'
    lineas.append(f'{unidades} y los fasores en forma polar (módulo∠ángulo).' if hay_fasores else f'{unidades}.')
    if hay_codigo:
        lineas += [
            'La caja «Código del problema» de cada problema trae su planteo en ngspice (si tiene un circuito), Python',
            'y Octave: tres programas sueltos, que se pueden copiar y correr por separado, y que las pruebas comparan',
            'con estas respuestas.',
        ]
    if hay_desarrollo:
        lineas += [
            'Los problemas desarrollados tienen además la caja «Desarrollo del problema», con el planteo, las',
            'ecuaciones, la solución y su verificación.',
        ]
    texto = '\n'.join([*lineas, '', *cuerpo]).rstrip('\n') + '\n'
    # Un '\f' o '\b' escrito sin r'' en el módulo se vuelve un carácter de control y rompe KaTeX en silencio.
    control = re.search(r'[\x00-\x08\x0b-\x1f]', texto)
    if control:
        linea = texto.count('\n', 0, control.start()) + 1
        raise ValueError(f'carácter de control {control.group()!r} en la línea {linea}: falta r"" en una cadena LaTeX')
    return texto


def cargar(clave: str) -> types.ModuleType:
    """Importa src/course/respuestas/<clave>/soluciones_<clave>.py."""
    ruta = ROOT / 'src' / 'course' / 'respuestas' / clave / f'soluciones_{clave}.py'
    sys.path.insert(0, str(ruta.parent))
    spec = importlib.util.spec_from_file_location(f'soluciones_{clave}', ruta)
    if spec is None or spec.loader is None:
        raise ImportError(f'{ruta}: no se puede importar')
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def main(clave: str) -> None:
    """Escribe la página de respuestas del capítulo."""
    modulo = cargar(clave)
    salida = ROOT / 'docs' / 'respuestas' / f'{modulo.ARCHIVO}.md'
    # Siempre LF, como en el repositorio: en Windows write_text escribiría CRLF y la página saldría cambiada.
    salida.write_text(pagina(modulo, clave, figuras_del_capitulo(clave)), encoding='utf-8', newline='\n')
    print(salida.relative_to(ROOT))


if __name__ == '__main__':
    main(*sys.argv[1:])
