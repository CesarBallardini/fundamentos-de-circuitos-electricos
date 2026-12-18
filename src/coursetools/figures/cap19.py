"""Gráficas y esquemas propios del capítulo 19 a partir de los valores de los apuntes.

Gráficas (matplotlib): la línea 1-3 con el modelo π y la apertura de la línea 2-3.
Esquemas (schemdraw, estilo común de esquemas.py): los circuitos de los ejemplos originales, con la red de tres barras
dibujada como la de src/coursetools/figures/cap10.py.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap19 slides/img/cap19 docs/apuntes/img/cap19
"""

import cmath
import math
import pathlib
import sys
from typing import TYPE_CHECKING

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from coursetools.figures import esquemas
from coursetools.figures.esquemas import elm, linea, nodo, ohm, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    import numpy.typing as npt
    import schemdraw
    from matplotlib.axes import Axes
    from matplotlib.figure import Figure

AZUL = '#257de0'
NARANJA = '#f47230'
AGUA = '#00b894'
TEXTO = '#191919'
TEXTO_2 = '#666666'
GRILLA = '#e6e6e6'

plt.rcParams.update(
    {
        'font.size': 18,
        'axes.edgecolor': TEXTO_2,
        'axes.labelcolor': TEXTO,
        'xtick.color': TEXTO_2,
        'ytick.color': TEXTO_2,
        'axes.spines.top': False,
        'axes.spines.right': False,
        'axes.grid': True,
        'grid.color': GRILLA,
        'grid.linewidth': 0.8,
        'legend.frameon': False,
    }
)

# Línea 1-3 de la red de tres barras (capítulo 10), con la susceptancia supuesta de los apuntes del capítulo 19.
Z_KM = complex(0.12, 0.40)
B_KM = 2.8e-6
LARGO = 120.0
V_NOM = 132e3

# Red de tres barras (capítulo 10): valores de pico por fase, 50 Hz.
LINEAS = {(0, 1): 80 * Z_KM, (0, 2): 120 * Z_KM, (1, 2): 50 * Z_KM}
E_G = 112e3 * cmath.exp(1j * math.radians(6))
E_R = 108e3
V_PICO_NOM = 107.78e3


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def abcd_pi(largo: float) -> tuple[complex, complex, complex, complex]:
    """Parámetros de transmisión del modelo π nominal de una línea de largo dado (km)."""
    z, y = Z_KM * largo, 1j * B_KM * largo
    a = 1 + z * y / 2
    return a, z, y * (1 + z * y / 4), a


def tension_receptor(p_w: float, fp: float, capacitiva: bool = False, v_s: float = V_NOM) -> float:
    """Tensión entre fases en el receptor (V) con la del emisor fija, para una carga P con factor de potencia fp."""
    a, b, _, _ = abcd_pi(LARGO)
    q = p_w * math.tan(math.acos(fp)) * (-1 if capacitiva else 1)
    s_fase = complex(p_w, q) / 3
    v_s_fase = v_s / math.sqrt(3)

    def emisor(u: float) -> float:
        return abs(a * u + b * (s_fase / u).conjugate())

    # Raíz superior (la de operación): se baja desde una tensión alta hasta el primer cruce y se refina por bisección.
    alto = 1.5 * v_s_fase
    paso = 0.002 * v_s_fase
    bajo = alto - paso
    while emisor(bajo) > v_s_fase:
        alto, bajo = bajo, bajo - paso
        if bajo < 0.2 * v_s_fase:
            return float('nan')
    for _ in range(200):
        medio = (alto + bajo) / 2
        if emisor(medio) > v_s_fase:
            alto = medio
        else:
            bajo = medio
    return (alto + bajo) / 2 * math.sqrt(3)


def linea_pi(destinos: list[pathlib.Path]) -> None:
    """Tensión del receptor en función de la carga y efecto Ferranti en función del largo."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.62))
    potencias = np.linspace(0, 80e6, 161)
    for fp, cap, color, rotulo in (
        (0.95, True, AGUA, 'fp 0.95 capacitivo'),
        (1.0, False, AZUL, 'fp 1'),
        (0.95, False, NARANJA, 'fp 0.95 inductivo'),
    ):
        v = [tension_receptor(p, fp, cap) / 1e3 for p in potencias]
        ax1.plot(potencias / 1e6, v, color=color, lw=2.6, label=rotulo)
    v_vacio = tension_receptor(0.0, 1.0) / 1e3
    print(f'Ferranti, 120 km, emisor a 132 kV: {v_vacio:.2f} kV en el receptor en vacío')
    for p in (40e6,):
        print(f'receptor con {p / 1e6:.0f} MW fp 0.95 ind.: {tension_receptor(p, 0.95) / 1e3:.2f} kV')
    ax1.axhline(132, color=TEXTO_2, lw=1.4, ls='--')
    ax1.text(79, 132.4, 'emisor: 132 kV', ha='right', va='bottom', fontsize=15, color=TEXTO_2)
    ax1.plot([0], [v_vacio], 'o', color=TEXTO, ms=8)
    ax1.annotate(
        f'vacío: {v_vacio:.2f} kV\n(efecto Ferranti)',
        xy=(0, v_vacio),
        xytext=(6, 136.4),
        fontsize=15,
        color=TEXTO,
        arrowprops={'arrowstyle': '-|>', 'color': TEXTO, 'lw': 1.4},
    )
    ax1.set_xlabel('potencia de la carga (MW)')
    ax1.set_ylabel('tensión del receptor\n(kV entre fases)')
    ax1.set_xlim(0, 80)
    ax1.set_ylim(104, 142)
    ax1.legend(loc='lower left', fontsize=15)
    ax1.set_title('línea de 120 km, emisor fijo', fontsize=17)

    largos = np.linspace(1, 400, 400)
    pi_nom = [(1 / abs(abcd_pi(km)[0]) - 1) * 100 for km in largos]
    gamma = cmath.sqrt(Z_KM * 1j * B_KM)
    distrib = [(1 / abs(cmath.cosh(gamma * km)) - 1) * 100 for km in largos]
    ax2.plot(largos, pi_nom, color=AZUL, lw=2.6, label='π nominal')
    ax2.plot(largos, distrib, color=NARANJA, lw=2.2, ls='--', label='parámetros distribuidos')
    for km in (120, 300):
        r = (1 / abs(abcd_pi(km)[0]) - 1) * 100
        rd = (1 / abs(cmath.cosh(gamma * km)) - 1) * 100
        print(f'Ferranti {km} km: π nominal {r:.3f} %, distribuida {rd:.3f} %')
        ax2.plot([km], [r], 'o', color=TEXTO, ms=7)
        # El rótulo de 300 km va a la izquierda del punto, debajo de la leyenda.
        xytext = (km - 105, r + 1.6) if km == 120 else (km - 175, r + 0.7)
        ax2.annotate(f'{km} km: {r:.2f} %', xy=(km, r), xytext=xytext, fontsize=15, color=TEXTO)
    ax2.set_xlabel('largo de la línea (km)')
    ax2.set_ylabel('subida de tensión\nen vacío (%)')
    ax2.set_xlim(0, 400)
    ax2.set_ylim(0, 10.5)
    ax2.legend(loc='upper left', fontsize=15)
    ax2.set_title('efecto Ferranti y largo', fontsize=17)
    fig.text(
        0.99,
        0.01,
        'datos supuestos: 0.12 + j0.40 Ω/km, 2.8 µS/km, 50 Hz',
        ha='right',
        va='bottom',
        fontsize=15,
        color=TEXTO_2,
    )
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    guardar(fig, destinos, 'grafica-linea-pi.png')


def y_bus(sin: tuple[int, int] | None = None) -> npt.NDArray[np.complex128]:
    """Matriz de admitancias de barra de la red de tres barras, armada rama por rama; sin = línea abierta."""
    y = np.zeros((3, 3), complex)
    for (k, m), z in LINEAS.items():
        if (k, m) == sin:
            continue
        a = np.zeros(3)
        a[k], a[m] = 1, -1
        y += np.outer(a, a) / z
    y[0, 0] += 1 / 25j
    y[2, 2] += 1 / 8j
    y[1, 1] += 1 / complex(200, 60) + 1e-3j
    return y


def estado(sin: tuple[int, int] | None = None) -> tuple[npt.NDArray[np.complex128], dict[tuple[int, int], complex]]:
    """Tensiones de barra y corrientes de línea (fasores de pico) con la línea `sin` abierta."""
    v = np.linalg.solve(y_bus(sin), np.array([E_G / 25j, 0, E_R / 8j]))
    corrientes = {km: (v[km[0]] - v[km[1]]) / z for km, z in LINEAS.items() if km != sin}
    return v, corrientes


def diagrama(
    ax: Axes,
    v: npt.NDArray[np.complex128],
    corrientes: dict[tuple[int, int], complex],
    sin: tuple[int, int] | None,
    titulo: str,
) -> None:
    """Dibuja la red con las tensiones de barra y las corrientes de línea."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0.3, 6.0)
    ax.set_aspect('equal')
    ax.axis('off')
    barras = {0: (1.2, 4.6), 1: (5.0, 1.6), 2: (8.8, 4.6)}
    for (k, m), _ in LINEAS.items():
        (x1, y1), (x2, y2) = barras[k], barras[m]
        abierta = (k, m) == sin
        ax.plot(
            [x1, x2],
            [y1, y2],
            color=TEXTO_2 if abierta else AZUL,
            lw=2.0 if abierta else 3.2,
            ls=(0, (4, 3)) if abierta else '-',
            zorder=1,
        )
        xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
        if abierta:
            texto = 'abierta'
            color = TEXTO_2
        else:
            texto = f'{abs(corrientes[(k, m)]):.0f} A'
            color = AZUL
        if (k, m) == (0, 2):
            # Debajo de la línea: arriba quedan los rótulos de las barras 1 y 3.
            ax.text(xm, ym - 0.22, texto, ha='center', va='top', fontsize=20, color=color)
        elif (k, m) == (0, 1):
            ax.text(xm - 0.6, ym, texto, ha='right', va='center', fontsize=20, color=color)
        else:
            ax.text(xm + 0.6, ym, texto, ha='left', va='center', fontsize=20, color=color)
    for k, (x, y) in barras.items():
        ax.plot([x - 0.55, x + 0.55], [y, y], color=TEXTO, lw=7, solid_capstyle='butt', zorder=3)
        mod = abs(v[k])
        ang = math.degrees(cmath.phase(v[k]))
        # Signo menos tipográfico (U+2212) en los ángulos, como en el texto de los apuntes.
        rot = f'{k + 1}: {mod / 1e3:.2f}∠{ang:.2f}° kV\n({mod / V_PICO_NOM * 100:.1f} %)'.replace('-', '−')
        # Los rótulos de las barras 1 y 3 se alinean con el extremo exterior de la barra, para que no se toquen.
        if k == 1:
            ax.text(x, y - 0.3, rot, ha='center', va='top', fontsize=16, color=TEXTO)
        elif k == 0:
            ax.text(x - 0.55, y + 0.3, rot, ha='left', va='bottom', fontsize=16, color=TEXTO, multialignment='center')
        else:
            ax.text(x + 0.55, y + 0.3, rot, ha='right', va='bottom', fontsize=16, color=TEXTO, multialignment='center')
    ax.set_title(titulo, fontsize=21)


def apertura_linea(destinos: list[pathlib.Path]) -> None:
    """La red de tres barras antes y después de abrir la línea 2-3."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7))
    v0, c0 = estado()
    v1, c1 = estado((1, 2))
    for k in range(3):
        print(f'barra {k + 1}: {abs(v0[k]) / 1e3:.2f} kV -> {abs(v1[k]) / 1e3:.2f} kV')
    for km in c0:
        despues = f'{abs(c1[km]):.1f}' if km in c1 else 'abierta'
        print(f'línea {km[0] + 1}-{km[1] + 1}: {abs(c0[km]):.1f} A -> {despues}')
    diagrama(ax1, v0, c0, None, 'red completa')
    diagrama(ax2, v1, c1, (1, 2), 'línea 2-3 abierta')
    fig.text(
        0.99,
        0.01,
        'datos supuestos (capítulo 10): 132 kV, 50 Hz, por fase, valores de pico; % de 107.78 kV',
        ha='right',
        va='bottom',
        fontsize=15,
        color=TEXTO_2,
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    guardar(fig, destinos, 'grafica-apertura-linea.png')


# Elementos de la red de tres barras que no están en LINEAS, como en cap10.py (ohmios por fase).
X_GENERADOR = 25.0
X_RED_EXTERNA = 8.0
Z_CARGA = complex(200, 60)
B_BANCO = 1e-3


def puerto(
    d: schemdraw.Drawing, x: float, arriba: float, abajo: float, tension: str, corriente: str | None, lado: str
) -> None:
    """Un puerto: dos bornes abiertos en x (arriba y abajo), su tensión con + y − en azul y la corriente que entra.

    lado = 'izquierda' si la red queda a la derecha del puerto (la corriente entra hacia la derecha); 'derecha', al
    revés. corriente es el rótulo de la flecha, o None para no dibujarla.
    """
    elm.Dot(open=True).at((x, arriba))
    elm.Dot(open=True).at((x, abajo))
    loc = 'top' if lado == 'izquierda' else 'bot'
    elm.Gap().down().at((x, arriba)).toy(abajo).label(('+', tension, '−'), loc=loc, color=AZUL, ofst=0.25)
    if corriente is not None:
        sentido, desde = ('right', x + 0.35) if lado == 'izquierda' else ('left', x - 0.35)
        esquemas.corriente(d, (desde, arriba), sentido, corriente)


def esquema_red_tres_puertos(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 19.3: la red de tres barras por fase, con las fem apagadas, en tres puertos.

    Cada puerto es una barra respecto del nodo 0, con su tensión y la corriente que entra por él.
    El dibujo de la red es el de red_por_fase de cap10.py; sólo cambian las fuentes, que quedan en
    corto, y los bornes de los puertos.
    """
    x1, x2, x3, alto, piso, arriba = 0, 9, 21, 0, -8, 3.5
    xp1, xp3 = x1 - 3.5, x3 + 3.5
    with esquemas.dibujo() as d:
        # Tierra común de las reactancias, la carga, el banco y los bornes de abajo de los puertos.
        elm.Line().right().at((xp1, piso)).tox(xp3)
        elm.Ground().at((x2 - 3, piso))
        z12, z13, z23 = LINEAS[(0, 1)], LINEAS[(0, 2)], LINEAS[(1, 2)]
        elm.Line().right().at((x1, alto)).length(0.5)
        linea('right', ohm(z12.real), ohm(z12.imag, True))
        elm.Line().right().tox(x2)
        linea('right', ohm(z23.real), ohm(z23.imag, True))
        elm.Line().right().tox(x3)
        elm.Line().up().at((x1, alto)).toy(arriba)
        elm.Line().right().length(2.5)
        linea('right', ohm(z13.real), ohm(z13.imag, True))
        elm.Line().right().tox(x3)
        elm.Line().down().toy(alto)
        secundario(x3 / 2, arriba - 1.0, 'línea 1-3, 120 km', fontsize=20)
        secundario(x2 / 2, alto - 1.0, 'línea 1-2, 80 km', fontsize=20)
        secundario((x2 + x3) / 2 + 1.5, alto - 1.0, 'línea 2-3, 50 km', fontsize=20)
        # Generador y red externa con la fem en corto: sólo quedan sus reactancias.
        for x, reactancia, loc in ((x1, X_GENERADOR, 'bot'), (x3, X_RED_EXTERNA, 'top')):
            elm.Line().down().at((x, alto)).length(2)
            elm.Inductor().down().label(ohm(reactancia, True), loc=loc, ofst=0.3)
            elm.Line().down().toy(piso)
        secundario(x1 + 2.3, piso + 2.4, 'generador,', fontsize=20)
        secundario(x1 + 2.3, piso + 1.7, 'fem en corto', fontsize=20)
        secundario(x3 - 2.4, piso + 2.4, 'red externa,', fontsize=20)
        secundario(x3 - 2.4, piso + 1.7, 'fem en corto', fontsize=20)
        # Carga (200 Ω y jX en serie) y banco de capacitores en la barra 2.
        xc, xb, xh = x2 - 1.2, x2 + 1.6, x2 + 5.0
        elm.Line().down().at((x2, alto)).length(1.8)
        elm.Line().left().tox(xc)
        elm.Resistor().down().label(ohm(Z_CARGA.real), loc='top', ofst=0.2)
        elm.Inductor().down().label(ohm(Z_CARGA.imag, True), loc='top', ofst=0.3)
        elm.Line().down().toy(piso)
        elm.Line().right().at((x2, alto - 1.8)).tox(xb)
        elm.Line().down().length(1.0)
        elm.Capacitor().down().label(f'$j{B_BANCO * 1000:g}$ mS', loc='bot', ofst=0.4)
        elm.Line().down().toy(piso)
        elm.Dot().at((x2, alto - 1.8))
        secundario(xc - 1.5, piso + 3.0, 'carga', fontsize=20)
        secundario(xb + 1.5, piso + 2.6, 'banco', fontsize=20)
        # Puertos: barra 1 y barra 3 a los costados, barra 2 a la derecha del banco, todos respecto del nodo 0.
        elm.Line().left().at((x1, alto)).tox(xp1)
        puerto(d, xp1, alto, piso, '$\\mathbf{V}_1$', '$\\mathbf{I}_1$', 'izquierda')
        elm.Line().right().at((x3, alto)).tox(xp3)
        puerto(d, xp3, alto, piso, '$\\mathbf{V}_3$', '$\\mathbf{I}_3$', 'derecha')
        elm.Line().right().at((xb, alto - 1.8)).tox(xh)
        elm.Dot().at((xb, alto - 1.8))
        y_borne = piso + 2.2
        puerto(d, xh, alto - 1.8, y_borne, '$\\mathbf{V}_2$', '$\\mathbf{I}_2$', 'derecha')
        elm.Line().down().at((xh, y_borne)).toy(piso)
        elm.Dot().at((xh, piso))
        nodo((x1, alto), '1', loc='left', ofst=(-0.25, 0.35))
        nodo((x2, alto), '2', ofst=(0, 0.15))
        nodo((x3, alto), '3', loc='right', ofst=(0.25, 0.35))
        nodo((x2 - 3, piso), '0', loc='bot', ofst=(0.5, -0.1))
    esquemas.guardar(d, destinos, 'esquema-red-tres-puertos')


def esquema_linea_pi(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 19.5: la línea 1-3 con el modelo π nominal, como red de dos puertos."""
    alto, x_a, x_b, x_r = 4.5, 3.5, 13.5, 17.0
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, alto)).tox(x_a)
        elm.Line().right().length(1.0)
        elm.Resistor().right().label('14.4 Ω')
        elm.Line().right().length(0.5)
        elm.Inductor().right().label('$j48$ Ω')
        elm.Line().right().tox(x_r)
        elm.Line().right().at((0, 0)).tox(x_r)
        for x, loc in ((x_a, 'bot'), (x_b, 'top')):
            elm.Line().down().at((x, alto)).length(0.75)
            elm.Capacitor().down().label('$j168$ µS', loc=loc, ofst=0.4)
            elm.Line().down().toy(0)
            elm.Dot().at((x, alto))
            elm.Dot().at((x, 0))
        puerto(d, 0, alto, 0, '$\\mathbf{V}_S$', '$\\mathbf{I}_S$', 'izquierda')
        elm.Dot(open=True).at((x_r, alto))
        elm.Dot(open=True).at((x_r, 0))
        elm.Gap().down().at((x_r, alto)).toy(0).label(('+', '$\\mathbf{V}_R$', '−'), loc='bot', color=AZUL, ofst=0.25)
        esquemas.corriente(d, (x_r - 1.3, alto), 'right', '$\\mathbf{I}_R = -\\mathbf{I}_2$')
        elm.Rect((x_a - 1.3, -0.9), (x_b + 1.3, alto + 1.7), ls='--', lw=1.4, color=TEXTO_2).right().at((0, 0))
        secundario((x_a + x_b) / 2, alto + 1.25, 'π nominal: $\\mathbf{Z}$ en serie, $\\mathbf{Y}/2$ en cada extremo')
        secundario(-1.6, -1.4, 'emisor')
        secundario(x_r + 1.6, -1.4, 'receptor')
        secundario((x_a + x_b) / 2, -1.5, 'línea 1-3, 120 km; por fase; datos supuestos')
    esquemas.guardar(d, destinos, 'esquema-linea-pi')


def esquema_kron_pi(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 19.6: el equivalente π de la red vista desde las barras 1 y 3 (Kron)."""
    alto, x_a, x_b, x_r = 4.5, 3.5, 17.5, 21.0
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, alto)).tox(x_a)
        elm.Line().right().length(3.25)
        elm.Resistor().right().label('6.93 Ω')
        elm.Line().right().length(0.5)
        elm.Inductor().right().label('$j25.43$ Ω')
        elm.Line().right().tox(x_r)
        elm.Line().right().at((0, 0)).tox(x_r)
        for x, loc, valor in ((x_a, 'bot', '$1.714 - j40.234$ mS'), (x_b, 'top', '$2.743 - j125.374$ mS')):
            elm.Line().down().at((x, alto)).length(0.75)
            elm.ResistorIEC().down().label(valor, loc=loc, ofst=0.3)
            elm.Line().down().toy(0)
            elm.Dot().at((x, 0))
        nodo((x_a, alto), '1', ofst=(0, 0.15))
        nodo((x_b, alto), '3', ofst=(0, 0.15))
        puerto(d, 0, alto, 0, '$\\mathbf{V}_1$', '$\\mathbf{I}_1$', 'izquierda')
        puerto(d, x_r, alto, 0, '$\\mathbf{V}_3$', '$\\mathbf{I}_3$', 'derecha')
        elm.Ground().at(((x_a + x_b) / 2, 0))
        secundario((x_a + x_b) / 2 + 0.3, alto - 1.0, 'línea equivalente 1-3')
        secundario((x_a + x_b) / 2, -1.6, 'barra 2 eliminada; valores de pico; datos supuestos')
    esquemas.guardar(d, destinos, 'esquema-kron-pi')


# Escala del símbolo de transformador de schemdraw (1.6 unidades de alto sin escalar), como en cap13.py.
ESCALA_TRAFO = 1.5


def transformador(x: float, y_abajo: float, alto: float) -> elm.Element:
    """Un transformador ideal con núcleo entre y = y_abajo y y = y_abajo + alto, con el primario en x.

    Los terminales se unen con conductores verticales a las dos líneas; los puntos de polaridad van arriba, del lado
    de afuera de cada devanado. Devuelve el elemento, con los anclajes p1, p2 (primario) y s1, s2 (secundario).
    """
    y0 = y_abajo + (alto - 1.6 * ESCALA_TRAFO) / 2
    t = elm.Transformer(t1=4, t2=4, core=True).scale(ESCALA_TRAFO).at((x, y0)).anchor('p2')
    for terminal in (t.p1, t.s1):
        elm.Line().up().at(terminal).toy(y_abajo + alto)
    for terminal in (t.p2, t.s2):
        elm.Line().down().at(terminal).toy(y_abajo)
    elm.Dot(radius=0.11).at((t.p1[0] - 0.32, t.p1[1] - 0.25))
    elm.Dot(radius=0.11).at((t.s1[0] + 0.32, t.s1[1] - 0.25))
    return t


def caja(x0: float, y0: float, x1: float, y1: float, rotulo: str) -> None:
    """Un rectángulo de trazos gris que encierra un bloque de dos puertos, con su rótulo centrado debajo."""
    elm.Rect((x0, y0), (x1, y1), ls='--', lw=1.4, color=TEXTO_2).right().at((0, 0))
    secundario((x0 + x1) / 2, y0 - 0.5, rotulo)


def esquema_transformador_alimentador(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 19.7: transformador (Z_T y 1:n ideal) y alimentador en cascada, con la carga."""
    alto, x_z, x_t = 4.5, 3.0, 8.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, alto)).tox(x_z)
        elm.ResistorIEC().right().label('$\\mathbf{Z}_T =$\n$1.960 + j43.52$ Ω', loc='top')
        elm.Line().right().tox(x_t)
        t = transformador(x_t, 0, alto)
        elm.Label().at((x_t + 0.55, alto + 0.45)).label('$1 : n$', fontsize=20)
        secundario(x_t, alto + 1.9, 'ideal, $n = 0.1$')
        x_s = t.s1[0]
        x_p2 = x_s + 7.5
        x_c = x_p2 + 3.0
        elm.Line().right().at((x_s, alto)).length(2.0)
        elm.ResistorIEC().right().label('$\\mathbf{Z}_a = 0.4 + j0.8$ Ω', loc='top')
        elm.Line().right().tox(x_c)
        elm.Line().down().at((x_c, alto)).length((alto - 3) / 2)
        elm.ResistorIEC().down().label('$\\mathbf{Z}_c =$\n$10.4544 + j5.0633$ Ω', loc='bot', ofst=0.35)
        elm.Line().down().toy(0)
        elm.Line().left().tox(x_s)
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        puerto(d, 0, alto, 0, '$\\mathbf{V}_1$', None, 'izquierda')
        esquemas.corriente(d, (0.35, alto), 'right', '$\\mathbf{I}_1$', loc='bot')
        elm.Dot(open=True).at((x_p2, alto))
        elm.Dot(open=True).at((x_p2, 0))
        elm.Gap().down().at((x_p2, alto)).toy(0).label(('+', '$\\mathbf{V}_2$', '−'), loc='bot', color=AZUL, ofst=0.25)
        esquemas.corriente(d, (x_p2 + 0.35, alto), 'right', '$-\\mathbf{I}_2$', loc='bot')
        caja(x_z - 1.3, -0.8, x_s + 0.7, alto + 2.6, 'transformador, $[\\mathbf{T}_{\\mathrm{tr}}]$')
        caja(x_s + 1.0, -0.8, x_p2 - 0.5, alto + 2.6, 'alimentador, $[\\mathbf{T}_a]$')
        secundario(-1.3, -1.3, 'barra de 132 kV')
        secundario(x_c + 1.4, -1.3, 'carga')
        secundario((x_z + x_p2) / 2, -2.2, 'por fase; datos supuestos (capítulo 13)')
    esquemas.guardar(d, destinos, 'esquema-transformador-alimentador')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_red_tres_puertos(destinos)
        esquema_linea_pi(destinos)
        esquema_kron_pi(destinos)
        esquema_transformador_alimentador(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    linea_pi(destinos)
    apertura_linea(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
