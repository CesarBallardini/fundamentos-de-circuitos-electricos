"""Genera la página de respuestas de un capítulo desde su módulo de soluciones.

Uso: python tools/generar_respuestas.py capNN

Lee docs/respuestas/src/capNN/soluciones_capNN.py, que define:

- TITULO: el título del capítulo («Leyes básicas»);
- ARCHIVO: el nombre de la página sin extensión («cap02-leyes-basicas»);
- SECCIONES: {'2.2': range(1, 8), …}, la sección del libro de cada problema (los «Problemas de mayor extensión» con
  la clave 'Mayor extensión');
- una función problema_N_M() por problema, que devuelve {magnitud: valor, 'metodo': …, 'nota': …}. Las magnitudes
  llevan la unidad en el nombre, entre corchetes: 'i_o [A]'.

y escribe docs/respuestas/<ARCHIVO>.md con una tabla por sección.
"""

import cmath
import importlib.util
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
RESERVADAS = ('metodo', 'nota')


def menos(texto):
    """El signo menos tipográfico (U+2212) en lugar del guion, fuera de las fórmulas."""
    return texto.replace('-', '−')


def es_fasor(valor):
    """Si el valor (o alguno de una lista) es un complejo con parte imaginaria apreciable."""
    if isinstance(valor, (list, tuple)):
        return any(es_fasor(v) for v in valor)
    if hasattr(valor, 'tolist') and not isinstance(valor, (int, float, complex)):
        return es_fasor(valor.tolist())
    return isinstance(valor, complex) and abs(valor.imag) >= 1e-12 * max(1.0, abs(valor.real))


def formatear(valor):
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


def celda(texto):
    """Texto apto para una celda de tabla Markdown."""
    return str(texto).replace('|', r'\|').replace('\n', ' ')


def respuesta(resultado):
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


def pagina(modulo, clave):
    """El Markdown completo de la página de respuestas."""
    numero = int(clave[3:]) if clave.startswith('cap') else clave
    lineas = [
        f'# Respuestas del capítulo {numero}: {modulo.TITULO}',
        '',
        'Respuestas de todos los problemas de fin de capítulo, calculadas con las soluciones de',
        f'`src/{clave}/soluciones_{clave}.py` y verificadas por sus pruebas.',
        'No provienen del apéndice de respuestas del libro.',
    ]
    cuerpo = []
    hay_fasores = False
    for seccion, numeros in modulo.SECCIONES.items():
        if not seccion[0].isdigit():
            titulo = seccion
        elif ' y ' in seccion or ',' in seccion or '–' in seccion:
            titulo = f'Secciones {seccion}'
        else:
            titulo = f'Sección {seccion}'
        cuerpo += [f'## {titulo}', '', '| Problema | Respuesta | Método |', '|---|---|---|']
        for n in numeros:
            nombre = f'problema_{numero}_{n}'
            resultado = getattr(modulo, nombre)()
            hay_fasores = hay_fasores or any(es_fasor(v) for v in resultado.values())
            metodo = resultado.get('metodo', '')
            if resultado.get('nota'):
                metodo = f'{metodo} *Nota: {resultado["nota"]}*'
            cuerpo.append(f'| {numero}.{n} | {celda(respuesta(resultado))} | {celda(metodo)} |')
        cuerpo.append('')
    unidades = 'Las magnitudes van en unidades del SI'
    lineas.append(f'{unidades} y los fasores en forma polar (módulo∠ángulo).' if hay_fasores else f'{unidades}.')
    texto = '\n'.join([*lineas, '', *cuerpo])
    # Un '\f' o '\b' escrito sin r'' en el módulo se vuelve un carácter de control y rompe KaTeX en silencio.
    control = re.search(r'[\x00-\x08\x0b-\x1f]', texto)
    if control:
        linea = texto.count('\n', 0, control.start()) + 1
        raise ValueError(f'carácter de control {control.group()!r} en la línea {linea}: falta r"" en una cadena LaTeX')
    return texto


def cargar(clave):
    """Importa docs/respuestas/src/<clave>/soluciones_<clave>.py."""
    ruta = ROOT / 'docs' / 'respuestas' / 'src' / clave / f'soluciones_{clave}.py'
    sys.path.insert(0, str(ruta.parent))
    spec = importlib.util.spec_from_file_location(f'soluciones_{clave}', ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def main(clave):
    """Escribe la página de respuestas del capítulo."""
    modulo = cargar(clave)
    salida = ROOT / 'docs' / 'respuestas' / f'{modulo.ARCHIVO}.md'
    salida.write_text(pagina(modulo, clave), encoding='utf-8')
    print(salida.relative_to(ROOT))


if __name__ == '__main__':
    main(*sys.argv[1:])
