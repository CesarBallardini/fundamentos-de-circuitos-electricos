"""Muestra con su figura los problemas recomendados de cada capítulo y los enlaza con sus respuestas.

Uso: python -m coursetools.practicar [capNN ...]           (sin capítulos: todos los que tienen página de respuestas)
     python -m coursetools.practicar --paginas capNN ...  (completa las páginas que faltan en practicar.json)

Para cada capítulo:

- lee los problemas de la columna «Para empezar» de la diapositiva «Para practicar» del mazo
  (slides/capNN-*.qmd); si el mazo no tiene esa columna, los de la tabla «Para practicar» de los apuntes
  (columna «Para empezar», o «Problemas» si es la única);
- busca las figuras de cada problema en src/course/respuestas/capNN/figuras.json y copia a slides/img/capNN/ las que
  falten, desde docs/respuestas/img/capNN/ (una imagen que ya está no se toca);
- escribe, justo después de la diapositiva «Para practicar», las diapositivas «Para practicar: las figuras (k de n)»
  entre las marcas <!-- practicar:inicio --> y <!-- practicar:fin -->: cada problema es una celda con su número y
  su figura, enlazada a su fila de la página de respuestas (../respuestas/capNN-<tema>/#pN-M); los problemas sin
  figura van en una línea «Sin figura: …», y una diapositiva en la que ninguno tiene figura se titula «Para
  practicar: sin figura (k de n)». Correrlo de nuevo reemplaza el bloque;
- en la tabla «Para practicar» de los apuntes, convierte los números de «Para empezar» en enlaces a la respuesta
  (../respuestas/capNN-<tema>.md#pN-M); los que ya son enlaces no se tocan.

Las notas del presentador y la referencia salen de src/course/respuestas/capNN/practicar.json:
{"4.10": {"pagina": 163, "tema": "superposición con una fuente dependiente"}, …}, con la página impresa donde
empieza el enunciado y una frase propia sobre lo que practica el problema. Con --paginas, la página de cada problema
recomendado que no la tiene se busca en el texto de las páginas del libro (book/work/capNN/pages/pNNNN.txt).

Las figuras se muestran a una escala fija de la imagen (ESCALA), para que sus rótulos se lean en el portátil, y en
cada diapositiva entran los problemas que caben en el área útil: ocho con figura y doce en total como máximo.
"""

import json
import math
import pathlib
import re
import shutil
import struct
import sys
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

ROOT = pathlib.Path(__file__).resolve().parents[2]
INICIO = '<!-- practicar:inicio -->'
FIN = '<!-- practicar:fin -->'
TITULO = 'Para practicar: las figuras'
TITULO_SIN_FIGURA = 'Para practicar: sin figura'  # una diapositiva en la que ningún problema tiene figura
NUMERO = re.compile(r'\d+\.\d+')

# Diseño de la grilla, en px de la diapositiva (1280 × 720, casi lo mismo que en la pantalla del portátil). Las
# imágenes del libro están a 200 ppp y sus rótulos van en letra de 8 pt (22 px): a escala 0.65 quedan de 14.4 px.
ESCALA = 0.65
# El área de la grilla: todo el ancho y, en alto, lo que deja el título arriba y la referencia y el pie abajo.
ANCHO_UTIL = 1260
ALTO_UTIL = 560
ALTO_SIN_FIGURA = 50  # la línea «Sin figura: …»; cada renglón más, ALTO_RENGLON
ALTO_RENGLON = 40
ANCHO_LETRA = 13  # ancho medio de un carácter de esa línea (letra de 0.8em)
ALTO_ROTULO = 34  # el número del problema, encima de su figura
SEPARACION_X = 36  # margen horizontal de cada celda (la mitad a cada lado)
ESPACIO = 10  # el espacio entre dos celdas de una fila, que el navegador agrega entre bloques en línea
SEPARACION_Y = 14  # margen debajo de cada celda
SEPARACION_FIGURAS = 12  # entre las figuras de un mismo problema
ANCHO_CELDA = ANCHO_UTIL - SEPARACION_X - ESPACIO  # el ancho máximo de una celda
MAXIMO_FIGURAS = 8  # problemas con figura por diapositiva
MAXIMO_PROBLEMAS = 12  # con los que no tienen figura; las notas llevan una frase por problema
PALABRAS_NOTAS = (60, 200)

# {problema: [figuras del libro]}, de figuras.json.
type Figuras = dict[str, list[str]]
# {figura: (ancho, alto)} en px de su imagen.
type Tamanos = dict[str, tuple[int, int]]
# {problema: {'pagina': página impresa, 'tema': frase}}, de practicar.json.
type Datos = dict[str, dict[str, Any]]


def clave_numerica(numero: str) -> tuple[int, ...]:
    """Orden de los números de problema: 4.9 antes que 4.10."""
    return tuple(int(x) for x in numero.split('.'))


def ancla(numero: str) -> str:
    """El id de la fila de un problema en la página de respuestas: «4.10» da «p4-10»."""
    return 'p' + numero.replace('.', '-')


def nombre_de_figura(figura: str) -> str:
    """Archivo de la imagen de una figura del libro: «4.78» da «fig-4-78.png»."""
    return f'fig-{figura.replace(".", "-")}.png'


def tamano_png(ruta: pathlib.Path) -> tuple[int, int]:
    """Ancho y alto en px de una imagen PNG, leídos del encabezado IHDR."""
    with open(ruta, 'rb') as f:
        cabecera = f.read(24)
    if cabecera[:8] != b'\x89PNG\r\n\x1a\n':
        raise ValueError(f'{ruta}: no es una imagen PNG')
    return struct.unpack('>II', cabecera[16:24])


def seccion_para_practicar(texto: str) -> tuple[int, int] | None:
    """(inicio, fin) de la sección «## Para practicar» de un texto, en caracteres.

    Va desde su título hasta el título siguiente de nivel 1 o 2, la marca de inicio del bloque generado o el final.
    """
    m = re.search(r'^## Para practicar\s*$', texto, re.M)
    if not m:
        return None
    siguiente = re.compile(rf'^##? |^{re.escape(INICIO)}', re.M)
    s = siguiente.search(texto, m.end())
    return m.start(), s.start() if s else len(texto)


def celdas(fila: str) -> list[str]:
    """Las celdas de una fila de tabla Markdown, sin los bordes."""
    return [c.strip() for c in fila.strip().strip('|').split('|')]


def tabla(texto: str) -> tuple[list[str], list[list[str]], list[tuple[int, int]]] | None:
    """(encabezado, filas, (inicio, fin) de cada fila) de la primera tabla Markdown del texto, o None."""
    lineas = texto.splitlines(keepends=True)
    posicion = 0
    encabezado: list[str] | None = None
    filas: list[list[str]] = []
    lugares: list[tuple[int, int]] = []
    for linea in lineas:
        if linea.startswith('|'):
            if encabezado is None:
                encabezado = celdas(linea)
            elif not re.fullmatch(r'\|[\s:|-]+\|?\s*', linea):
                filas.append(celdas(linea))
                lugares.append((posicion, posicion + len(linea.rstrip('\r\n'))))
        elif encabezado is not None:
            break
        posicion += len(linea)
    if encabezado is None:
        return None
    return encabezado, filas, lugares


def columna_recomendada(encabezado: list[str]) -> int | None:
    """Índice de la columna con los problemas recomendados: «Para empezar» o, si es la única, «Problemas»."""
    for nombre in ('Para empezar', 'Problemas'):
        if nombre in encabezado:
            return encabezado.index(nombre)
    return None


def problemas_de_la_tabla(texto: str) -> list[tuple[str, str]]:
    """[(problema, sección)] de la columna recomendada de la tabla «Para practicar», o [] si no la hay."""
    seccion = seccion_para_practicar(texto)
    if not seccion:
        return []
    datos = tabla(texto[seccion[0] : seccion[1]])
    if not datos:
        return []
    encabezado, filas, _ = datos
    k = columna_recomendada(encabezado)
    if k is None:
        return []
    vistos: set[str] = set()
    problemas: list[tuple[str, str]] = []
    for fila in filas:
        for numero in NUMERO.findall(re.sub(r'\]\([^)]*\)', ']', fila[k])):
            if numero not in vistos:
                vistos.add(numero)
                problemas.append((numero, fila[0]))
    return problemas


def archivo(carpeta: str, clave: str, extension: str) -> pathlib.Path:
    """El único archivo <clave>-*.<extensión> de una carpeta; falla si no hay ninguno."""
    hallados = sorted((ROOT / carpeta).glob(f'{clave}-*.{extension}'))
    if not hallados:
        raise FileNotFoundError(f'no hay {carpeta}/{clave}-*.{extension}')
    return hallados[0]


def cargar_json(ruta: pathlib.Path) -> dict[str, Any]:
    """El contenido de un JSON, o {} si no existe."""
    return json.loads(ruta.read_text(encoding='utf-8')) if ruta.exists() else {}


def celda(figuras: list[str], tamanos: Tamanos) -> tuple[float, float, bool, float]:
    """(ancho, alto, apiladas, escala) de la celda de un problema con sus figuras.

    Las figuras van lado a lado o, si así no entran a lo ancho, apiladas; a ESCALA, salvo que la celda no quepa
    sola en el área útil: entonces se achica lo justo.
    """
    medidas = [tamanos[f] for f in figuras]
    juntas = SEPARACION_FIGURAS * (len(medidas) - 1)
    ancho, alto, apiladas = sum(w for w, _ in medidas), max(h for _, h in medidas), False
    if ancho * ESCALA + juntas > ANCHO_CELDA:
        ancho, alto, apiladas, juntas = max(w for w, _ in medidas), sum(h for _, h in medidas), True, 0
    escala = min(ESCALA, (ANCHO_CELDA - juntas) / ancho, (ALTO_UTIL - ALTO_ROTULO - SEPARACION_Y) / alto)
    if apiladas:
        return ancho * escala, alto * escala + ALTO_ROTULO + juntas, True, escala
    return ancho * escala + juntas, alto * escala + ALTO_ROTULO, False, escala


def alto_de_la_grilla(medidas: list[tuple[float, float]]) -> float:
    """Alto que ocupan celdas (ancho, alto) puestas en filas de ANCHO_UTIL, como las acomoda el navegador."""
    alto, fila_ancho, fila_alto = 0.0, 0.0, 0.0
    for w, h in medidas:
        if fila_ancho and fila_ancho + w + SEPARACION_X > ANCHO_UTIL:
            alto += fila_alto
            fila_ancho, fila_alto = 0.0, 0.0
        fila_ancho += w + SEPARACION_X + ESPACIO
        fila_alto = max(fila_alto, h + SEPARACION_Y)
    return alto + fila_alto


def alto_sin_figura(problemas: list[str]) -> int:
    """Alto de la línea «Sin figura: …» con esos problemas (0 si no hay): uno o más renglones."""
    if not problemas:
        return 0
    caracteres = len('Sin figura: ' + ', '.join(problemas) + '.')
    return ALTO_SIN_FIGURA + ALTO_RENGLON * (math.ceil(caracteres * ANCHO_LETRA / ANCHO_UTIL) - 1)


def entra(grupo: list[str], figuras: Figuras, tamanos: Tamanos) -> bool:
    """Si los problemas de un grupo caben en una diapositiva: en el área útil y con MAXIMO_FIGURAS."""
    medidas = [celda(figuras[p], tamanos)[:2] for p in grupo if figuras.get(p)]
    sin_figura = [p for p in grupo if not figuras.get(p)]
    alto = alto_de_la_grilla(medidas) + alto_sin_figura(sin_figura)
    return len(medidas) <= MAXIMO_FIGURAS and alto <= ALTO_UTIL


def repartir(
    problemas: list[str],
    figuras: Figuras,
    tamanos: Tamanos,
    admite: Callable[[list[str]], bool] | None = None,
) -> list[list[str]]:
    """Reparte los problemas, en orden, en diapositivas que entren (ver `entra`), con MAXIMO_PROBLEMAS.

    Busca las menos diapositivas posibles y, entre los repartos con esa cantidad, el más parejo (la menor suma de
    los cuadrados de la cantidad de problemas de cada una). Un problema solo siempre entra: su celda se achica.
    `admite(grupo)`, si se da, descarta además los grupos que no cumplen otra condición (la extensión de las notas).
    """
    # mejor[i]: (diapositivas, suma de cuadrados, inicio del último grupo) para los primeros i problemas.
    mejor: list[tuple[float, float, int]] = [(0, 0, 0)] + [(math.inf, math.inf, 0)] * len(problemas)
    for i in range(1, len(problemas) + 1):
        for j in range(max(0, i - MAXIMO_PROBLEMAS), i):
            grupo = problemas[j:i]
            if len(grupo) > 1 and not (entra(grupo, figuras, tamanos) and (admite is None or admite(grupo))):
                continue
            candidato = (mejor[j][0] + 1, mejor[j][1] + (i - j) ** 2, j)
            mejor[i] = min(mejor[i], candidato)
    grupos: list[list[str]] = []
    i = len(problemas)
    while i:
        j = mejor[i][2]
        grupos.insert(0, problemas[j:i])
        i = j
    return grupos


def lista(elementos: list[str]) -> str:
    """«a», «a y b», «a, b y c»."""
    return elementos[0] if len(elementos) == 1 else ', '.join(elementos[:-1]) + ' y ' + elementos[-1]


def rango_de_paginas(paginas: list[int]) -> str:
    """«p. 162» o «pp. 162–164»."""
    a, b = min(paginas), max(paginas)
    return f'p. {a}' if a == b else f'pp. {a}–{b}'


def celda_markdown(clave: str, problema: str, figuras: list[str], tamanos: Tamanos, enlace: str) -> str:
    """El Markdown de la celda de un problema: su número y sus figuras, todo dentro del enlace a la respuesta."""
    _, _, apiladas, escala = celda(figuras, tamanos)
    imagenes = []
    for f in figuras:
        w = round(tamanos[f][0] * escala)
        estilo = 'max-height: none; margin: 0' + ('; display: block; margin-inline: auto' if apiladas else '')
        alt = f'Figura {f} del libro, del problema {problema}.'
        imagenes.append(f'![{alt}](img/{clave}/{nombre_de_figura(f)}){{width="{w}" style="{estilo}"}}')
    rotulo = f'[{problema}]{{style="display: block; font-size: 0.7em; font-weight: bold; line-height: 1.5"}}'
    estilo = f'display: inline-block; vertical-align: top; margin: 0 {SEPARACION_X // 2}px {SEPARACION_Y}px'
    return f'[{rotulo}{" ".join(imagenes)}]({enlace}){{style="{estilo}"}}'


def notas(grupo: list[str], secciones: dict[str, str], datos: Datos, figuras: Figuras) -> str:
    """Las notas del presentador de una diapositiva de figuras: qué secciones cubre y qué practica cada problema.

    Falla si no tienen entre PALABRAS_NOTAS[0] y PALABRAS_NOTAS[1] palabras.
    """
    lineas = lineas_de_notas(grupo, secciones, datos, figuras)
    palabras = len(' '.join(lineas).split())
    if not PALABRAS_NOTAS[0] <= palabras <= PALABRAS_NOTAS[1]:
        raise ValueError(f'notas de {palabras} palabras para {lista(grupo)}: se piden {PALABRAS_NOTAS}')
    return '\n'.join(lineas)


def lineas_de_notas(grupo: list[str], secciones: dict[str, str], datos: Datos, figuras: Figuras) -> list[str]:
    """Las oraciones de las notas de una diapositiva de figuras, una por renglón."""
    nombres: list[str] = []
    for p in grupo:
        # «Problemas de mayor extensión» queda «problemas de «mayor extensión»».
        nombre = re.sub(r'^Problemas? de ', '', secciones[p])
        if nombre not in nombres:
            nombres.append(nombre)
    lineas = [
        f'Este grupo reúne problemas de {lista([f"«{n}»" for n in nombres])}.',
        'Cada problema, con su figura o sin ella, enlaza con su fila de la página de respuestas: resultado y método.',
    ]
    lineas += [f'{p}: {datos[p]["tema"]}.' for p in grupo]
    if len(grupo) == 1 and figuras.get(grupo[0]):
        lineas.append('La figura va sola en la diapositiva: más pequeña, sus rótulos no se leerían en una pantalla.')
    if any(not figuras.get(p) for p in grupo):
        lineas.append(
            'Los problemas de la línea «Sin figura» no citan una figura propia; también enlazan con su respuesta.'
        )
    lineas.append('Conviene resolver cada problema antes de abrir su respuesta y comparar también el método.')
    return lineas


def bloque(
    clave: str,
    pagina_de_respuestas: str,
    problemas: list[str],
    secciones: dict[str, str],
    figuras: Figuras,
    tamanos: Tamanos,
    datos: Datos,
) -> str:
    """El Markdown de las diapositivas de figuras, entre las marcas de inicio y fin."""

    def admite(grupo: list[str]) -> bool:
        palabras = len(' '.join(lineas_de_notas(grupo, secciones, datos, figuras)).split())
        return palabras <= PALABRAS_NOTAS[1]

    grupos = repartir(problemas, figuras, tamanos, admite)
    partes = [INICIO]
    for k, grupo in enumerate(grupos, 1):
        enlaces = {p: f'../respuestas/{pagina_de_respuestas}/#{ancla(p)}' for p in grupo}
        titulo = TITULO if any(figuras.get(p) for p in grupo) else TITULO_SIN_FIGURA
        partes += ['', f'## {titulo} ({k} de {len(grupos)})', '', '::: {style="text-align: center"}']
        partes += [celda_markdown(clave, p, figuras[p], tamanos, enlaces[p]) for p in grupo if figuras.get(p)]
        sin_figura = [f'[{p}]({enlaces[p]})' for p in grupo if not figuras.get(p)]
        if sin_figura:
            partes += ['', f'[Sin figura: {lista(sin_figura)}.]{{style="font-size: 0.8em"}}']
        partes += [':::', '', '::: {.ref}']
        primero, ultimo = grupo[0], grupo[-1]
        cuales = f'Problema {primero}' if primero == ultimo else f'Problemas {primero} a {ultimo}'
        partes += [f'{cuales}, {rango_de_paginas([datos[p]["pagina"] for p in grupo])}.', ':::', '']
        partes += ['::: {.notes}', notas(grupo, secciones, datos, figuras), ':::']
    partes += ['', FIN]
    return '\n'.join(partes) + '\n'


def quitar_bloque(texto: str) -> str:
    """El texto sin el bloque generado (de la marca de inicio a la de fin)."""
    i = texto.find(INICIO)
    if i < 0:
        return texto
    j = texto.index(FIN, i) + len(FIN)
    antes, despues = texto[:i].rstrip('\n'), texto[j:].lstrip('\n')
    return antes + '\n' + ('\n' + despues if despues else '')


def poner_bloque(texto: str, nuevo: str) -> str:
    """El mazo con el bloque `nuevo` justo después de la diapositiva «Para practicar», en lugar del anterior."""
    texto = quitar_bloque(texto)
    seccion = seccion_para_practicar(texto)
    if not seccion:
        raise ValueError('el mazo no tiene la diapositiva «## Para practicar»')
    antes, despues = texto[: seccion[1]].rstrip('\n'), texto[seccion[1] :]
    return antes + '\n\n' + nuevo + ('\n' + despues if despues else '')


def enlazar_apuntes(texto: str, pagina_de_respuestas: str) -> str:
    """Los apuntes con los números de la columna recomendada de «Para practicar» enlazados a su respuesta."""
    seccion = seccion_para_practicar(texto)
    datos = tabla(texto[seccion[0] : seccion[1]]) if seccion else None
    k = columna_recomendada(datos[0]) if datos else None
    if seccion is None or datos is None or k is None:
        return texto
    partes: list[str] = []
    ultimo = 0
    for inicio, fin in datos[2]:
        inicio, fin = inicio + seccion[0], fin + seccion[0]
        columnas = texto[inicio:fin].split('|')
        elementos: list[str] = []
        for elemento in columnas[k + 1].split(','):
            elemento = elemento.strip()
            if NUMERO.fullmatch(elemento):
                elemento = f'[{elemento}](../respuestas/{pagina_de_respuestas}.md#{ancla(elemento)})'
            elementos.append(elemento)
        columnas[k + 1] = ' ' + ', '.join(elementos) + ' '
        partes += [texto[ultimo:inicio], '|'.join(columnas)]
        ultimo = fin
    return ''.join(partes) + texto[ultimo:]


def paginas_del_libro(clave: str) -> dict[str, int]:
    """{problema: página impresa donde empieza} según el texto de las páginas del libro (book/work/capNN/pages/).

    Cuenta desde el encabezado «Problemas»; un renglón que empieza con el número de un problema (con o sin
    asterisco) seguido de una palabra con mayúscula o de un inciso («a) »), en el mismo renglón o en el siguiente,
    abre su enunciado. Los problemas van en orden: si un número aparece en varias páginas (en la página del encabezado
    pueden quedar preguntas de repaso con los mismos números), vale la primera que no es anterior a la del problema
    previo.
    """
    candidatas: dict[str, list[int]] = {}
    empezado = False
    for ruta in sorted((ROOT / 'book' / 'work' / clave / 'pages').glob('p*.txt')):
        lineas = [x.strip() for x in ruta.read_text(encoding='utf-8').splitlines()]
        if not empezado:
            encabezado = [i for i, x in enumerate(lineas) if re.fullmatch(r'Problemas\d*', x)]
            if not encabezado:
                continue
            empezado, lineas = True, lineas[encabezado[0] + 1 :]
        for i, linea in enumerate(lineas):
            m = re.fullmatch(r'\*?(\d+\.\d+)(?:\s+(.*))?', linea)
            if not m or m.group(1).split('.')[0] != str(int(clave[3:])):
                continue
            resto = m.group(2) or next((x for x in lineas[i + 1 :] if x), '')
            if re.match(r'[¿¡]?[A-ZÁÉÍÓÚÑ][a-záéíóúñ]|[a-h]\) ', resto):
                candidatas.setdefault(m.group(1), []).append(int(ruta.stem[1:]) - 28)
    paginas: dict[str, int] = {}
    previa = 0
    for problema in sorted(candidatas, key=clave_numerica):
        siguientes = [p for p in candidatas[problema] if p >= previa]
        if siguientes:
            paginas[problema] = previa = siguientes[0]
    return paginas


def problemas_recomendados(clave: str) -> list[tuple[str, str]]:
    """[(problema, sección)] del mazo o, si el mazo no tiene la columna «Para empezar», de los apuntes."""
    problemas = problemas_de_la_tabla(archivo('slides', clave, 'qmd').read_text(encoding='utf-8'))
    return problemas or problemas_de_la_tabla(archivo('docs/apuntes', clave, 'md').read_text(encoding='utf-8'))


def completar_paginas(clave: str) -> None:
    """Agrega a practicar.json los problemas recomendados que faltan, con su página y el tema vacío."""
    ruta = ROOT / 'src' / 'course' / 'respuestas' / clave / 'practicar.json'
    datos = cargar_json(ruta)
    paginas = paginas_del_libro(clave)
    for problema, _ in problemas_recomendados(clave):
        entrada = datos.setdefault(problema, {'pagina': None, 'tema': ''})
        if entrada.get('pagina') is None:
            entrada['pagina'] = paginas.get(problema)
            print(f'{problema}: página {entrada["pagina"]}')
    datos = dict(sorted(datos.items(), key=lambda par: clave_numerica(par[0])))
    texto = json.dumps(datos, ensure_ascii=False, indent=1) + '\n'
    ruta.write_text(texto, encoding='utf-8', newline='\n')


def preparar_figuras(clave: str, problemas: list[str], figuras: Figuras) -> Tamanos:
    """Copia a slides/img/<clave>/ las figuras que faltan y devuelve {figura: (ancho, alto)} de las del mazo."""
    destino = ROOT / 'slides' / 'img' / clave
    tamanos: Tamanos = {}
    for p in problemas:
        for f in figuras.get(p, []):
            imagen = destino / nombre_de_figura(f)
            if not imagen.exists():
                destino.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / 'docs' / 'respuestas' / 'img' / clave / nombre_de_figura(f), imagen)
            tamanos[f] = tamano_png(imagen)
    return tamanos


def revisar(problemas: list[str], datos: Datos, anclas: set[str]) -> None:
    """Falla si a algún problema le falta el ancla en la página de respuestas, la página o el tema."""
    sin_ancla = [p for p in problemas if ancla(p) not in anclas]
    sin_datos = [p for p in problemas if not (datos.get(p, {}).get('pagina') and datos.get(p, {}).get('tema'))]
    if sin_ancla:
        raise ValueError(f'sin fila en la página de respuestas: {", ".join(sin_ancla)}')
    if sin_datos:
        raise ValueError(f'sin página o tema en practicar.json: {", ".join(sin_datos)}')


def escribir(ruta: pathlib.Path, texto: str) -> None:
    """Escribe el texto con fin de línea LF, sólo si cambió."""
    if ruta.read_text(encoding='utf-8') != texto:
        ruta.write_text(texto, encoding='utf-8', newline='\n')
        print(f'{ruta.relative_to(ROOT).as_posix()}: actualizado')


def capitulo(clave: str) -> None:
    """Escribe las diapositivas de figuras del mazo y los enlaces de los apuntes de un capítulo."""
    respuestas = archivo('docs/respuestas', clave, 'md')
    src = ROOT / 'src' / 'course' / 'respuestas' / clave
    pares = problemas_recomendados(clave)
    problemas = [p for p, _ in pares]
    figuras = cargar_json(src / 'figuras.json')
    datos = cargar_json(src / 'practicar.json')
    revisar(problemas, datos, set(re.findall(r'id="(p\d+-\d+)"', respuestas.read_text(encoding='utf-8'))))
    tamanos = preparar_figuras(clave, problemas, figuras)
    nuevo = bloque(clave, respuestas.stem, problemas, dict(pares), figuras, tamanos, datos)
    mazo = archivo('slides', clave, 'qmd')
    escribir(mazo, poner_bloque(mazo.read_text(encoding='utf-8'), nuevo))
    apuntes = archivo('docs/apuntes', clave, 'md')
    escribir(apuntes, enlazar_apuntes(apuntes.read_text(encoding='utf-8'), respuestas.stem))
    sin_figura = [p for p in problemas if not figuras.get(p)]
    diapositivas = nuevo.count('## Para practicar: ')
    print(f'{clave}: {len(problemas)} problemas, {diapositivas} diapositivas, sin figura: {sin_figura}')


def main(argumentos: list[str]) -> None:
    """Corre sobre los capítulos pedidos o, sin ninguno, sobre todos los que tienen página de respuestas."""
    paginas = argumentos[:1] == ['--paginas']
    claves = argumentos[1:] if paginas else argumentos
    if not claves:
        claves = sorted(r.name[:5] for r in (ROOT / 'docs' / 'respuestas').glob('cap[0-9][0-9]-*.md'))
    for clave in claves:
        completar_paginas(clave) if paginas else capitulo(clave)


if __name__ == '__main__':
    main(sys.argv[1:])
