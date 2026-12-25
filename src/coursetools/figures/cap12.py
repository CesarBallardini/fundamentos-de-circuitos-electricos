"""Gráficas y esquemas propios del capítulo 12 a partir de los valores de los apuntes (fasores eficaces).

Gráficas (matplotlib): fasores de fase y de línea, potencia instantánea, neutro cortado y componentes simétricas.
Esquemas (schemdraw, estilo común de esquemas.py): los circuitos de los ejemplos originales (alimentador de 13.2 kV,
banco de capacitores, carga de cuatro hilos, dos wattímetros), los de los ejemplos 12.3, 12.4 y 12.5 del libro y
los de los problemas de práctica 12.2 (y 12.6), 12.3, 12.4, 12.5 y 12.15, que el libro no dibuja.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap12 slides/img/cap12 docs/apuntes/img/cap12
"""

import cmath
import math
import pathlib
import sys
from typing import TYPE_CHECKING, Any

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, FancyArrowPatch
from schemdraw.segments import SegmentText

from coursetools.figures import esquemas
from coursetools.figures.esquemas import NOTA, elm, nodo, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Sequence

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

# Red de 220/380 V, 50 Hz, secuencia abc (valores eficaces).
F_RED = 50.0
OMEGA_RED = 2 * math.pi * F_RED
V_FASE = 220.0
A = cmath.rect(1, math.radians(120))
V_AN = complex(V_FASE, 0)
V_BN = V_FASE * A**2
V_CN = V_FASE * A

# Carga del ejemplo del banco de capacitores (antes de corregir): 150 kW con fp 0.75.
P_TOTAL = 150e3
FP = 0.75

# Carga desbalanceada del ejemplo del neutro cortado.
Z_A = 11.0
Z_B = 22.0
Z_C = (220**2 / 3300) * cmath.exp(1j * math.acos(0.8))

# Los esquemas de este capítulo que el mazo muestra chicos llevan sus textos secundarios a 20 pt (no a los 16 de
# NOTA), para que midan al menos 16 px en un portátil de 1366x768.
NOTA_ANCHO = 20


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def flecha(
    ax: Axes, origen: complex, fin: complex, color: str, ancho: float = 3.0, estilo: str = '-', cabeza: float = 24
) -> None:
    """Dibuja un fasor como flecha entre dos puntos del plano complejo."""
    ax.add_patch(
        FancyArrowPatch(
            (origen.real, origen.imag),
            (fin.real, fin.imag),
            arrowstyle='-|>',
            mutation_scale=cabeza,
            color=color,
            lw=ancho,
            linestyle=estilo,
            shrinkA=0,
            shrinkB=0,
        )
    )


def plano(ax: Axes, limite: float, unidad: str = 'V') -> None:
    """Ejes cuadrados centrados en el origen, sin grilla."""
    ax.set_xlim(-limite, limite)
    ax.set_ylim(-limite, limite)
    ax.set_aspect('equal')
    ax.grid(False)
    ax.axhline(0, color=GRILLA, lw=1.2, zorder=0)
    ax.axvline(0, color=GRILLA, lw=1.2, zorder=0)
    ax.set_xlabel(f'Re ({unidad})')
    ax.set_ylabel(f'Im ({unidad})')


def fasores_fase_linea(destinos: list[pathlib.Path]) -> None:
    """Tensiones de fase y de línea de una red de 220/380 V en secuencia abc."""
    fases = {'an': V_AN, 'bn': V_BN, 'cn': V_CN}
    lineas = {'ab': V_AN - V_BN, 'bc': V_BN - V_CN, 'ca': V_CN - V_AN}
    for nombre, v in lineas.items():
        print(f'fasores: V{nombre} = {abs(v):.2f} V a {math.degrees(cmath.phase(v)):.1f}°')

    fig, ax = plt.subplots(figsize=(6.7, 6.7))
    plano(ax, 430)
    puntas = {'a': V_AN, 'b': V_BN, 'c': V_CN}
    # Triángulo de las tensiones de línea entre las puntas de las de fase.
    for inicio, fin in (('b', 'a'), ('c', 'b'), ('a', 'c')):
        flecha(ax, puntas[inicio], puntas[fin], NARANJA, ancho=1.8, estilo='--')
    for nombre, v in fases.items():
        flecha(ax, 0j, v, AZUL)
        desplazamiento = v / abs(v) * 50
        ax.text(
            (v + desplazamiento).real,
            (v + desplazamiento).imag,
            f'$\\mathbf{{V}}_{{{nombre}}}$',
            color=AZUL,
            ha='center',
            va='center',
        )
    for nombre, v in lineas.items():
        flecha(ax, 0j, v, NARANJA)
        # V_bc apunta hacia abajo: su rótulo va al costado de la punta, lejos del borde.
        lugar = v + 40 + 30j if nombre == 'bc' else v + v / abs(v) * 55
        ax.text(
            lugar.real,
            lugar.imag,
            f'$\\mathbf{{V}}_{{{nombre}}}$',
            color=NARANJA,
            ha='left' if nombre == 'bc' else 'center',
            va='center',
        )
    ax.add_patch(Arc((0, 0), 260, 260, theta1=0, theta2=30, color=TEXTO_2, lw=1.5))
    ax.text(150, 38, '30°', color=TEXTO_2, fontsize=16)
    ax.set_xticks([-400, -200, 0, 200, 400])
    ax.set_yticks([-400, -200, 0, 200, 400])
    ax.set_title('220/380 V, secuencia abc:\nfase 220 V, línea 381.1 V', fontsize=16, color=TEXTO)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-fasores-fase-linea.png')


def potencia_instantanea(destinos: list[pathlib.Path]) -> None:
    """Tensiones de fase y potencia instantánea por fase y total de una carga balanceada."""
    theta = math.acos(FP)
    s_fase = P_TOTAL / FP / 3
    i_fase = s_fase / V_FASE
    v_pico = math.sqrt(2) * V_FASE
    # Extremos exactos de p_fase = S(cos θ + cos(2ωt − θ)).
    p_max = s_fase * (math.cos(theta) + 1)
    p_min = s_fase * (math.cos(theta) - 1)
    print(
        f'potencia: V pico {v_pico:.2f} V, I pico {math.sqrt(2) * i_fase:.2f} A, '
        f'p fase máx {p_max / 1e3:.2f} kW, mín {p_min / 1e3:.2f} kW, total {3 * s_fase * FP / 1e3:.2f} kW'
    )

    t = np.linspace(0, 0.04, 2000)
    fig, (ax_v, ax_p) = plt.subplots(2, 1, figsize=(8.9, 6.3), sharex=True)
    colores = (AZUL, NARANJA, AGUA)
    total = np.zeros_like(t)
    for k, (nombre, color) in enumerate(zip('abc', colores, strict=True)):
        desfase = -2 * math.pi * k / 3
        v = v_pico * np.cos(OMEGA_RED * t + desfase)
        i = math.sqrt(2) * i_fase * np.cos(OMEGA_RED * t + desfase - theta)
        p = v * i
        total += p
        ax_v.plot(t * 1e3, v, color=color, lw=2.2, label=f'$v_{{{nombre}n}}$')
        ax_p.plot(t * 1e3, p / 1e3, color=color, lw=1.8, label=f'$p_{nombre}$')
    ax_p.plot(t * 1e3, total / 1e3, color=TEXTO, lw=3, label='$p_a + p_b + p_c$')
    ax_v.set_ylabel('tensión (V)')
    ax_v.set_yticks([-v_pico, 0, v_pico])
    ax_v.set_yticklabels([f'{-v_pico:.1f}', '0', f'{v_pico:.1f}'])
    ax_v.set_ylim(-1.25 * v_pico, 1.6 * v_pico)
    ax_v.legend(loc='upper center', ncol=3, fontsize=15)
    ax_p.set_ylabel('potencia (kW)')
    ax_p.set_yticks([0, 50, 150])
    ax_p.set_xlabel('t (ms)')
    ax_p.legend(loc='upper center', ncol=4, fontsize=15)
    ax_p.set_ylim(-30, 215)
    # Los extremos de cada fase, en el eje de la derecha: a la izquierda chocarían con el 0 y el 150.
    extremos = [p_min / 1e3, p_max / 1e3]
    ax_p.set_yticks(extremos, minor=True)
    ax_p.grid(True, which='minor', axis='y')
    ax_p.tick_params(axis='y', which='minor', length=0)
    ax_extremos = ax_p.twinx()
    ax_extremos.set_ylim(ax_p.get_ylim())
    ax_extremos.set_yticks(extremos, [f'{e:.2f}' for e in extremos])
    ax_extremos.grid(False)
    ax_v.set_title('Carga balanceada de 150 kW, fp 0.75, en 220/380 V, 50 Hz', fontsize=16, color=TEXTO)
    fig.align_ylabels()
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-potencia-instantanea.png')


def neutro_cortado(destinos: list[pathlib.Path]) -> None:
    """Corrimiento del neutro de la carga desbalanceada al cortarse el neutro."""
    admitancias = [1 / Z_A, 1 / Z_B, 1 / Z_C]
    fuentes = [V_AN, V_BN, V_CN]
    v_nn = sum(y * v for y, v in zip(admitancias, fuentes, strict=True)) / sum(admitancias)
    print(f'neutro cortado: VNn = {abs(v_nn):.2f} V a {math.degrees(cmath.phase(v_nn)):.2f}°')
    for nombre, v in zip('ABC', fuentes, strict=True):
        carga = v - v_nn
        print(f'  V{nombre}N = {abs(carga):.1f} V a {math.degrees(cmath.phase(carga)):.2f}°')

    fig, ax = plt.subplots(figsize=(6.3, 6.3))
    plano(ax, 300)
    # Ventana ajustada al triángulo de las fuentes, para que los rótulos tengan lugar.
    ax.set_xlim(-160, 290)
    ax.set_ylim(-225, 225)
    ax.set_xticks([-100, 0, 100, 200])
    ax.set_yticks([-200, -100, 0, 100, 200])
    puntas = dict(zip('abc', fuentes, strict=True))
    for inicio, fin in (('a', 'b'), ('b', 'c'), ('c', 'a')):
        ax.plot(
            [puntas[inicio].real, puntas[fin].real],
            [puntas[inicio].imag, puntas[fin].imag],
            color=TEXTO_2,
            lw=1,
            ls=':',
        )
    for nombre, v in puntas.items():
        flecha(ax, 0j, v, AZUL, ancho=2.2)
        desplazamiento = v / abs(v) * 22
        ax.text((v + desplazamiento).real, (v + desplazamiento).imag, nombre, color=TEXTO, ha='center', va='center')
    # Desplazamiento de cada rótulo para que no tape las flechas.
    rotulos = {'a': (16, 22), 'b': (28, -4), 'c': (8, 26)}
    for nombre, v in puntas.items():
        flecha(ax, v_nn, v, NARANJA, ancho=2.6)
        medio = (v_nn + v) / 2
        ax.text(
            medio.real + rotulos[nombre][0],
            medio.imag + rotulos[nombre][1],
            f'{abs(v - v_nn):.1f} V',
            color=NARANJA,
            fontsize=15,
        )
    flecha(ax, 0j, v_nn, AGUA, ancho=2.6)
    ax.plot([0], [0], 'o', color=AZUL, ms=8)
    ax.plot([v_nn.real], [v_nn.imag], 'o', color=NARANJA, ms=8)
    ax.text(-36, -24, 'n', color=AZUL)
    ax.text(v_nn.real + 10, v_nn.imag + 8, 'N', color=NARANJA)
    # Debajo de la flecha verde, entre ella y la de la fase a.
    ax.text(68, 6, f'{abs(v_nn):.2f} V', color=AGUA, fontsize=15)
    ax.set_title('Neutro cortado: tensiones de fuente (azul)\ny de carga (naranja)', fontsize=15, color=TEXTO)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-neutro-cortado.png')


def componentes_simetricas(destinos: list[pathlib.Path]) -> None:
    """Corrientes de la carga de cuatro hilos (con neutro) como suma de sus componentes simétricas."""
    corrientes = [V_AN / Z_A, V_BN / Z_B, V_CN / Z_C]
    i_a, i_b, i_c = corrientes
    i_0 = (i_a + i_b + i_c) / 3
    i_1 = (i_a + A * i_b + A**2 * i_c) / 3
    i_2 = (i_a + A**2 * i_b + A * i_c) / 3
    for nombre, i in (('0', i_0), ('1', i_1), ('2', i_2)):
        print(f'componentes: I{nombre} = {abs(i):.3f} A a {math.degrees(cmath.phase(i)):.2f}°')
    # Fase a: (1, 1, 1); fase b: (1, a², a); fase c: (1, a, a²).
    giros = {'a': (1, 1), 'b': (A**2, A), 'c': (A, A**2)}

    # Rótulo de cada corriente, puesto a mano para que no tape las puntas.
    rotulos = {'a': (18.5, -2.6), 'b': (-3.6, -11.0), 'c': (7.5, 15.3)}

    fig, ax = plt.subplots(figsize=(6.3, 6.3))
    plano(ax, 23, unidad='A')
    ax.set_xlim(-8, 24)
    ax.set_ylim(-14, 18)
    for (nombre, (giro_1, giro_2)), i in zip(giros.items(), corrientes, strict=True):
        flecha(ax, 0j, i, TEXTO, ancho=1.6, estilo='--', cabeza=18)
        punta_0 = i_0
        punta_1 = punta_0 + giro_1 * i_1
        punta_2 = punta_1 + giro_2 * i_2
        flecha(ax, 0j, punta_0, AGUA, ancho=3.2, cabeza=20)
        flecha(ax, punta_0, punta_1, AZUL, ancho=3.2, cabeza=20)
        flecha(ax, punta_1, punta_2, NARANJA, ancho=3.2, cabeza=14)
        ax.text(
            *rotulos[nombre],
            f'$\\mathbf{{I}}_{nombre}$ = {abs(i):.0f} A',
            color=TEXTO,
            ha='center',
            va='center',
            fontsize=16,
        )
    for color, rotulo in (
        (AGUA, f'$\\mathbf{{I}}_0$ = {abs(i_0):.2f} A'),
        (AZUL, f'$\\mathbf{{I}}_1$ = {abs(i_1):.2f} A'),
        (NARANJA, f'$\\mathbf{{I}}_2$ = {abs(i_2):.2f} A'),
    ):
        ax.plot([], [], color=color, lw=3.2, label=rotulo)
    ax.legend(loc='lower right', fontsize=15)
    ax.set_title(
        'Carga de cuatro hilos: cada corriente\nes $\\mathbf{I}_0 + \\mathbf{I}_1 + \\mathbf{I}_2$ (girados)',
        fontsize=16,
        color=TEXTO,
    )
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-componentes-simetricas.png')


# Esquemas de circuitos (schemdraw). Las tres fases se dibujan en filas: a arriba, b en el medio, c abajo.

MAS_MENOS = ('+', '', '−')


class Wattimetro(elm.Source):
    """Wattímetro: el círculo de los instrumentos de schemdraw (como MeterA o MeterV) con la letra W.

    El círculo va en serie con la línea (bobina de corriente); la bobina de tensión se dibuja como un conductor que
    sale del círculo hacia la línea de referencia.
    """

    def __init__(self, **kwargs: Any) -> None:
        """El círculo de la fuente de schemdraw, sin signos, con la W en el centro."""
        super().__init__(**kwargs)
        self.segments.append(SegmentText((0.5, 0), 'W', fontsize=NOTA_ANCHO))


def esquema_alimentador(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 12.3: equivalente por fase del alimentador de 13.2 kV y la planta."""
    xa, alto = 13, 7
    with esquemas.dibujo() as d:
        # Fuente de fase de la barra, con el + arriba.
        elm.Line().up().at((0, 0)).length(2)
        elm.SourceV().up().label('$\\mathbf{V}_{an} = 7621.0\\angle 0^\\circ$ V', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        nodo((0, alto), 'a')
        secundario(-3.1, 1.2, 'barra de 13.2 kV')
        secundario(-3.1, 0.6, '50 Hz, por fase')
        # Línea de 8 km: R y X en serie.
        elm.Line().right().length(1.5)
        esquemas.corriente(d, (0.5, alto), 'right', '$\\mathbf{I}_a$')
        elm.Resistor().right().label('2.40 Ω')
        elm.Line().right().length(1)
        elm.Inductor().right().label('$j3.04$ Ω')
        elm.Line().right().tox(xa)
        secundario(5.5, alto + 1.5, 'línea de 8 km (datos supuestos)')
        nodo((xa, alto), 'A')
        # Planta: impedancia constante en estrella, por fase.
        elm.Line().down().at((xa, alto)).length(0.5)
        elm.Resistor().down().label('52.27 Ω', loc='bot')
        elm.Inductor().down().label('$j25.32$ Ω', loc='bot')
        elm.Line().down().toy(0)
        elm.Label().at((xa - 1.2, alto - 1.3)).label('+', color=AZUL)
        elm.Label().at((xa - 1.4, alto / 2)).label('$\\mathbf{V}_{AN}$', color=AZUL)
        elm.Label().at((xa - 1.2, 1.3)).label('−', color=AZUL)
        secundario(xa + 3.4, alto / 2 + 0.3, 'planta: 3 MVA')
        secundario(xa + 3.4, alto / 2 - 0.3, 'fp 0.9 a 13.2 kV')
        # Retorno por el neutro (ficticio en el equivalente por fase).
        elm.Line().left().tox(0)
        nodo((0, 0), 'n', loc='bot', ofst=(0, -0.1))
        nodo((xa, 0), 'N', loc='bot', ofst=(0, -0.1))
        secundario(xa / 2, -0.7, 'neutro (retorno del equivalente por fase)')
    esquemas.guardar(d, destinos, 'esquema-alimentador')


FILAS: dict[str, float] = {'a': 12, 'b': 6, 'c': 0}


def rama(
    desde: tuple[float, float],
    sentido: str,
    resistencia: str,
    reactancia: str,
    reactivo: type[elm.Element] = elm.Inductor,
    loc: str = 'bot',
    largo: float = 6,
) -> None:
    """Una impedancia R + jX como resistor y bobina (o capacitor) en serie, con un tramo de conductor a cada lado."""
    tramo = (largo - 4) / 2
    getattr(elm.Line(), sentido)().at(desde).length(tramo)
    getattr(elm.Resistor(), sentido)().length(2).label(resistencia, loc=loc)
    getattr(reactivo(), sentido)().length(2).label(reactancia, loc=loc)
    getattr(elm.Line(), sentido)().length(tramo)


def fuente_estrella(rotulos: Sequence[str], x_n: float = 0) -> float:
    """Tres fuentes horizontales con el − en el neutro común n (a la izquierda) y el + en a, b, c.

    Devuelve la abscisa de los terminales a, b y c.
    """
    y_a, y_c = FILAS['a'], FILAS['c']
    elm.Line().down().at((x_n, y_a)).toy(y_c)
    for fase, rotulo in zip('abc', rotulos, strict=True):
        y = FILAS[fase]
        elm.Line().right().at((x_n, y)).length(2)
        elm.SourceV().right().label(rotulo, loc='bot', ofst=0.25)
    nodo((x_n, FILAS['b']), 'n', loc='left', ofst=(-0.15, 0))
    return x_n + 5


def fuente_delta(rotulos: Sequence[str], x_s: float = 4, x_izq: float = 0) -> float:
    """Tres fuentes en delta dibujadas en escalera: Vab entre a y b, Vbc entre b y c, Vca por la izquierda.

    Cada fuente tiene el + en el primer terminal de su nombre (Vab: + en a). rotulos son los de Vab, Vbc y Vca.
    Devuelve la abscisa de los terminales a, b y c.
    """
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    for abajo, rotulo in ((y_b, rotulos[0]), (y_c, rotulos[1])):
        elm.Line().up().at((x_s, abajo)).length(1.5)
        elm.SourceV().up().label(rotulo, loc='bot', ofst=0.3)
        elm.Line().up().length(1.5)
    elm.Line().left().at((x_s, y_a)).tox(x_izq)
    elm.Line().down().length(1.5)
    elm.SourceV().down().label(rotulos[2], loc='top', ofst=0.3)
    elm.Line().down().toy(y_c)
    elm.Line().right().tox(x_s)
    for fase in 'abc':
        nodo((x_s, FILAS[fase]), fase, loc='top', ofst=(-0.35, 0.05))
    return x_s


def carga_delta(
    x_1: float, x_2: float, resistencia: str, reactancia: str, reactivo: type[elm.Element] = elm.Inductor
) -> None:
    """Una delta balanceada en escalera: AB y BC en la vertical x_1, CA en la vertical x_2 (la línea b termina en B).

    Las flechas de las corrientes de fase van de A a B, de B a C y de C a A.
    """
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    elm.Line().right().at((x_1, y_a)).tox(x_2)
    elm.Line().right().at((x_1, y_c)).tox(x_2)
    for arriba in (y_a, y_b):
        rama((x_1, arriba), 'down', resistencia, reactancia, reactivo)
    rama((x_2, y_c), 'up', resistencia, reactancia, reactivo, loc='top', largo=y_a - y_c)
    nodo((x_1, y_a), 'A')
    nodo((x_1, y_b), 'B', loc='left', ofst=(-0.15, 0.35))
    nodo((x_1, y_c), 'C', loc='bot', ofst=(0, -0.1))


def esquema_ejemplo_12_3(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 12.3 del libro (sin figura): fuente en estrella de 100 V a 10° y delta de 8 + j4 Ω por rama."""
    with esquemas.dibujo() as d:
        x_t = fuente_estrella(
            (
                '$\\mathbf{V}_{an} = 100\\angle 10^\\circ$ V',
                '$\\mathbf{V}_{bn} = 100\\angle{-110^\\circ}$ V',
                '$\\mathbf{V}_{cn} = 100\\angle 130^\\circ$ V',
            )
        )
        for fase in 'abc':
            nodo((x_t, FILAS[fase]), fase)
        x_1, x_2 = 13, 18
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_t + 2.5, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        carga_delta(x_1, x_2, '8 Ω', '$j4$ Ω')
        esquemas.corriente(d, (x_1, FILAS['a'] - 0.1), 'down', '$\\mathbf{I}_{AB}$', loc='top')
        esquemas.corriente(d, (x_1, FILAS['b'] - 0.1), 'down', '$\\mathbf{I}_{BC}$', loc='top')
        esquemas.corriente(d, (x_2, FILAS['c'] + 0.1), 'up', '$\\mathbf{I}_{CA}$', loc='top')
        secundario((x_1 + x_2) / 2, FILAS['a'] + 1.6, 'carga en delta, balanceada', fontsize=NOTA_ANCHO)
        secundario(1.5, FILAS['a'] + 1.6, 'secuencia abc', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-ejemplo-12-3')


def esquema_ejemplo_12_4(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 12.4 del libro (sin figura): fuente en delta de 330 V y delta de 20 − j15 Ω por rama."""
    with esquemas.dibujo() as d:
        x_t = fuente_delta(
            (
                '$\\mathbf{V}_{ab} = 330\\angle 0^\\circ$ V',
                '$\\mathbf{V}_{bc} = 330\\angle{-120^\\circ}$ V',
                '$\\mathbf{V}_{ca} = 330\\angle 120^\\circ$ V',
            )
        )
        x_1, x_2 = x_t + 11, x_t + 16
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_1 - 3, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        carga_delta(x_1, x_2, '20 Ω', '$-j15$ Ω', reactivo=elm.Capacitor)
        esquemas.corriente(d, (x_1, FILAS['a'] - 0.1), 'down', '$\\mathbf{I}_{AB}$', loc='top')
        esquemas.corriente(d, (x_1, FILAS['b'] - 0.1), 'down', '$\\mathbf{I}_{BC}$', loc='top')
        esquemas.corriente(d, (x_2, FILAS['c'] + 0.1), 'up', '$\\mathbf{I}_{CA}$', loc='top')
        secundario((x_1 + x_2) / 2, FILAS['a'] + 1.6, 'carga en delta, balanceada', fontsize=NOTA_ANCHO)
        secundario(x_t / 2, FILAS['a'] + 1.6, 'fuente en delta, secuencia abc', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-ejemplo-12-4')


def esquema_ejemplo_12_5(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 12.5 del libro (sin figura): fuente en delta de 210 V y estrella de 40 + j25 Ω por fase."""
    with esquemas.dibujo() as d:
        x_t = fuente_delta(
            (
                '$\\mathbf{V}_{ab} = 210\\angle 0^\\circ$ V',
                '$\\mathbf{V}_{bc} = 210\\angle{-120^\\circ}$ V',
                '$\\mathbf{V}_{ca} = 210\\angle 120^\\circ$ V',
            )
        )
        x_1 = x_t + 9
        x_n = x_1 + 6
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_1 - 3, y), 'right', f'$\\mathbf{{I}}_{fase}$')
            nodo((x_1, y), fase.upper())
            rama((x_1, y), 'right', '40 Ω', '$j25$ Ω', loc='top')
        elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
        nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))
        secundario((x_1 + x_n) / 2, FILAS['a'] + 1.6, 'carga en estrella, balanceada', fontsize=NOTA_ANCHO)
        secundario(x_t / 2, FILAS['a'] + 1.6, 'fuente en delta, secuencia abc', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-ejemplo-12-5')


def esquema_banco_por_fase(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 12.7, por fase: la planta como R y L, y el banco en estrella como C_Y."""
    xc, xp, alto = 8, 16, 8
    with esquemas.dibujo() as d:
        elm.Line().up().at((0, 0)).length(2.5)
        elm.SourceV().up().label('$\\mathbf{V}_{an} = 219.4\\angle 0^\\circ$ V', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        secundario(-3.0, 1.3, 'barra de 220/380 V', fontsize=NOTA_ANCHO)
        secundario(-3.0, 0.6, '50 Hz, por fase', fontsize=NOTA_ANCHO)
        elm.Line().right().tox(xp)
        esquemas.corriente(d, (1.2, alto), 'right', '$\\mathbf{I}_L$')
        nodo((xc, alto), 'A')
        # Banco en estrella: un capacitor por fase, entre la línea y el neutro.
        elm.Line().down().at((xc, alto)).length(2)
        elm.Capacitor().down().label('$C_Y = 1829$ µF', loc='bot')
        elm.Line().down().toy(0)
        esquemas.corriente(d, (xc, alto - 0.3), 'down', '$\\mathbf{I}_C$', loc='bot')
        secundario(xc - 1.6, alto / 2, 'banco', fontsize=NOTA_ANCHO)
        # Planta: 150 kW con fp 0.75, como impedancia en estrella.
        elm.Line().down().at((xp, alto)).length(1)
        esquemas.corriente(d, (xp, alto - 0.1), 'down', '$\\mathbf{I}_P$', loc='bot')
        elm.Resistor().down().label('0.5415 Ω', loc='bot')
        elm.Inductor().down().label('$j0.4776$ Ω', loc='bot')
        elm.Line().down().toy(0)
        secundario(xp - 1.8, alto / 2 + 0.7, 'planta', fontsize=NOTA_ANCHO)
        secundario(xp - 1.8, alto / 2, '150 kW', fontsize=NOTA_ANCHO)
        secundario(xp - 1.8, alto / 2 - 0.7, 'fp 0.75', fontsize=NOTA_ANCHO)
        elm.Line().left().tox(0)
        elm.Dot().at((xc, 0))
        nodo((xc, 0), 'N', loc='bot', ofst=(0, -0.1))
        secundario(xp / 2, alto + 1.5, 'datos supuestos', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-banco-por-fase')


def esquema_banco_conexiones(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 12.7: el banco de 82.98 kvar en delta y en estrella sobre las líneas."""
    with esquemas.dibujo() as d:
        # En delta: C_ab y C_bc en la vertical x_1, C_ca en la vertical x_2 (la línea b termina en B).
        x_1, x_2 = 4, 9
        y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
        for fase in 'abc':
            elm.Line().right().at((0, FILAS[fase])).tox(x_1)
            nodo((0, FILAS[fase]), fase, loc='left', ofst=(-0.15, 0))
        elm.Line().right().at((x_1, y_a)).tox(x_2)
        elm.Line().right().at((x_1, y_c)).tox(x_2)
        for arriba in (y_a, y_b):
            elm.Line().down().at((x_1, arriba)).length(1.5)
            elm.Capacitor().down().label('609.8 µF', loc='bot')
            elm.Line().down().length(1.5)
        elm.Line().up().at((x_2, y_c)).length(4.5)
        elm.Capacitor().up().label('609.8 µF', loc='top')
        elm.Line().up().toy(y_a)
        for fase in 'abc':
            elm.Dot().at((x_1, FILAS[fase]))
        secundario(x_2 / 2, y_a + 1.6, 'en delta: 380 V por capacitor', fontsize=NOTA_ANCHO)
        # En estrella: un capacitor de cada línea al neutro del banco.
        x_0 = x_2 + 5
        x_n = x_0 + 7
        for fase in 'abc':
            y = FILAS[fase]
            nodo((x_0, y), fase, loc='left', ofst=(-0.15, 0))
            elm.Line().right().at((x_0, y)).length(2)
            elm.Capacitor().right().label('1829 µF')
            elm.Line().right().tox(x_n)
        elm.Line().down().at((x_n, y_a)).toy(y_c)
        nodo((x_n, y_b), 'N', loc='right', ofst=(0.15, 0))
        secundario((x_0 + x_n) / 2, y_a + 1.6, 'en estrella: 219.4 V por capacitor', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-banco-conexiones')


def separar_filas(paso: float) -> None:
    """Fija la separación vertical entre las filas de las fases a, b y c (6 para las ramas R + jX en vertical)."""
    FILAS.update(a=2 * paso, b=paso, c=0)


def carga_estrella_cuatro_hilos(x_1: float, x_n: float) -> None:
    """Las tres cargas monofásicas del tablero de 220/380 V, de cada línea al neutro N de la carga."""
    for fase, potencia in zip('abc', ('4.4 kW', '2.2 kW', '3.3 kVA, fp 0.8'), strict=True):
        y = FILAS[fase]
        nodo((x_1, y), fase.upper())
        elm.Line().right().at((x_1, y)).length(1)
        if fase == 'c':
            elm.Resistor().right().label('11.73 Ω')
            elm.Inductor().right().label('$j8.80$ Ω')
        else:
            elm.Resistor().right().label('11 Ω' if fase == 'a' else '22 Ω')
        elm.Line().right().tox(x_n)
        secundario(x_1 + (4 if fase == 'c' else 2.5), y - 0.8, potencia, fontsize=NOTA_ANCHO)
    elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
    nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))


def fuente_tablero() -> float:
    """La fuente en estrella de 220/380 V de los ejemplos de cuatro hilos; devuelve la abscisa de a, b y c."""
    x_t = fuente_estrella(
        (
            '$220\\angle 0^\\circ$ V',
            '$220\\angle{-120^\\circ}$ V',
            '$220\\angle 120^\\circ$ V',
        )
    )
    for fase in 'abc':
        nodo((x_t, FILAS[fase]), fase)
    return x_t


def esquema_cuatro_hilos(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 12.8: carga desbalanceada de cuatro hilos, con un corte en el neutro."""
    separar_filas(4.5)
    with esquemas.dibujo() as d:
        x_t = fuente_tablero()
        x_1 = x_t + 6
        x_n = x_1 + 8
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_t + 2, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        carga_estrella_cuatro_hilos(x_1, x_n)
        # Neutro: de N a n por debajo de la fila c, con el corte que estudia la segunda parte del ejemplo.
        y_0 = FILAS['c'] - 2.5
        elm.Line().down().at((0, FILAS['c'])).toy(y_0)
        elm.Line().right().tox(x_t + 1)
        elm.Switch().right().label('corte', loc='top', color=NOTA['color'], fontsize=NOTA_ANCHO)
        elm.Line().right().tox(x_n)
        elm.Line().up().toy(FILAS['c'])
        esquemas.corriente(d, (x_n - 1.5, y_0), 'left', '$\\mathbf{I}_a + \\mathbf{I}_b + \\mathbf{I}_c$', loc='bot')
        secundario((x_t + x_n) / 2 + 2, y_0 + 0.6, 'neutro', fontsize=NOTA_ANCHO)
        secundario(2.5, FILAS['a'] + 1.6, 'tablero de 220/380 V, 50 Hz', fontsize=NOTA_ANCHO)
        secundario((x_1 + x_n) / 2, FILAS['a'] + 1.6, 'cargas monofásicas (datos supuestos)', fontsize=NOTA_ANCHO)
    separar_filas(6)
    esquemas.guardar(d, destinos, 'esquema-cuatro-hilos')


def wattimetro(punto: tuple[float, float], hacia_b: str, rotulo: str) -> None:
    """Un wattímetro en serie con la línea que pasa por punto; su bobina de tensión baja (o sube) hasta la línea b.

    Los ± marcan la entrada de la bobina de corriente (a la izquierda) y el extremo de la bobina de tensión que va a
    la misma línea.
    """
    x, y = punto
    signo = -1 if hacia_b == 'down' else 1
    medidor = Wattimetro().right().at((x - 1.5, y)).label(rotulo, loc='top' if signo < 0 else 'bot', ofst=0.15)
    borde = (medidor.center[0], medidor.center[1] + signo * 0.5)
    elm.Line().at(borde).to((borde[0], FILAS['b']))
    elm.Dot().at((borde[0], FILAS['b']))
    elm.Label().at((medidor.start[0] + 0.3, y - signo * 0.45)).label('±', fontsize=NOTA_ANCHO)
    elm.Label().at((borde[0] + 0.4, borde[1] + signo * 0.4)).label('±', fontsize=NOTA_ANCHO)


def esquema_dos_wattimetros(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 12.10.1: W1 en la línea a y W2 en la c, con las bobinas de tensión a b."""
    separar_filas(4.5)
    with esquemas.dibujo() as d:
        x_t = fuente_tablero()
        x_w = x_t + 3
        x_1 = x_w + 5
        x_n = x_1 + 8
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_w + 1.4, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        wattimetro((x_w, FILAS['a']), 'down', '$W_1$')
        wattimetro((x_w, FILAS['c']), 'up', '$W_2$')
        carga_estrella_cuatro_hilos(x_1, x_n)
        y_0 = FILAS['c'] - 2.5
        elm.Line(ls='--').down().at((0, FILAS['c'])).toy(y_0)
        elm.Line(ls='--').right().tox(x_n)
        elm.Line(ls='--').up().toy(FILAS['c'])
        secundario((x_t + x_n) / 2, y_0 - 0.7, 'neutro: sólo en la carga de cuatro hilos', fontsize=NOTA_ANCHO)
        secundario((x_1 + x_n) / 2, FILAS['a'] + 1.6, 'carga de cuatro hilos de la sección 12.8', fontsize=NOTA_ANCHO)
    separar_filas(6)
    esquemas.guardar(d, destinos, 'esquema-dos-wattimetros')


# Esquemas de los problemas de práctica que el libro no dibuja (12.2 y 12.6, 12.3, 12.4, 12.5 y 12.15).


def impedancia(desde: tuple[float, float], sentido: str, rotulo: str, loc: str = 'bot', largo: float = 6) -> None:
    """Una impedancia dada en forma polar, como el rectángulo de schemdraw, con un tramo de conductor a cada lado."""
    tramo = (largo - 2) / 2
    getattr(elm.Line(), sentido)().at(desde).length(tramo)
    getattr(elm.ResistorIEC(), sentido)().length(2).label(rotulo, loc=loc)
    getattr(elm.Line(), sentido)().length(tramo)


def carga_delta_polar(x_1: float, x_2: float, rotulo: str) -> None:
    """La delta balanceada de carga_delta con cada rama dibujada como una sola impedancia en forma polar."""
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    elm.Line().right().at((x_1, y_a)).tox(x_2)
    elm.Line().right().at((x_1, y_c)).tox(x_2)
    for arriba in (y_a, y_b):
        impedancia((x_1, arriba), 'down', rotulo)
    impedancia((x_2, y_c), 'up', rotulo, loc='top', largo=y_a - y_c)
    nodo((x_1, y_a), 'A')
    nodo((x_1, y_b), 'B', loc='left', ofst=(-0.15, 0.35))
    nodo((x_1, y_c), 'C', loc='bot', ofst=(0, -0.1))


def corrientes_de_fase_delta(d: schemdraw.Drawing, x_1: float, x_2: float) -> None:
    """Las flechas de IAB, IBC e ICA sobre las ramas de una delta dibujada por carga_delta o carga_delta_polar."""
    esquemas.corriente(d, (x_1, FILAS['a'] - 0.1), 'down', '$\\mathbf{I}_{AB}$', loc='top')
    esquemas.corriente(d, (x_1, FILAS['b'] - 0.1), 'down', '$\\mathbf{I}_{BC}$', loc='top')
    esquemas.corriente(d, (x_2, FILAS['c'] + 0.1), 'up', '$\\mathbf{I}_{CA}$', loc='top')


def esquema_practica_12_2(destinos: list[pathlib.Path]) -> None:
    """Prácticas 12.2 y 12.6: generador en estrella con 0.4 + j0.3 Ω, línea de 0.6 + j0.7 Ω, carga de 24 + j19 Ω."""
    with esquemas.dibujo() as d:
        x_t = fuente_estrella(
            (
                '$\\mathbf{V}_{an} = 120\\angle 30^\\circ$ V',
                '$\\mathbf{V}_{bn} = 120\\angle{-90^\\circ}$ V',
                '$\\mathbf{V}_{cn} = 120\\angle 150^\\circ$ V',
            )
        )
        x_a, x_carga = x_t + 6, x_t + 13
        x_n = x_carga + 6
        for fase in 'abc':
            y = FILAS[fase]
            rama((x_t, y), 'right', '0.4 Ω', '$j0.3$ Ω', loc='top')
            nodo((x_a, y), fase)
            rama((x_a, y), 'right', '0.6 Ω', '$j0.7$ Ω', loc='top', largo=7)
            esquemas.corriente(d, (x_a + 0.3, y), 'right', f'$\\mathbf{{I}}_{fase}$', loc='bot')
            nodo((x_carga, y), fase.upper())
            rama((x_carga, y), 'right', '24 Ω', '$j19$ Ω', loc='top')
        elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
        nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))
        arriba = FILAS['a'] + 2.2
        secundario((x_t + x_a) / 2 - 1, arriba, 'generador en estrella, secuencia abc', fontsize=NOTA_ANCHO)
        secundario((x_a + x_carga) / 2 + 1.5, arriba, 'línea', fontsize=NOTA_ANCHO)
        secundario((x_carga + x_n) / 2 + 1, arriba, 'carga en estrella', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-practica-12-2')


def esquema_practica_12_3(destinos: list[pathlib.Path]) -> None:
    """Problema de práctica 12.3: fuente en estrella con VAB = 180∠−20° V y delta de 20∠40° Ω por rama."""
    with esquemas.dibujo() as d:
        x_t = fuente_estrella(('$\\mathbf{V}_{an}$', '$\\mathbf{V}_{bn}$', '$\\mathbf{V}_{cn}$'))
        for fase in 'abc':
            nodo((x_t, FILAS[fase]), fase)
        x_1, x_2 = 13, 18
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_t + 2.5, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        carga_delta_polar(x_1, x_2, '20∠40° Ω')
        corrientes_de_fase_delta(d, x_1, x_2)
        secundario((x_1 + x_2) / 2, FILAS['a'] + 1.6, 'carga en delta, balanceada', fontsize=NOTA_ANCHO)
        secundario(3, FILAS['a'] + 1.6, 'fuente en estrella, secuencia abc', fontsize=NOTA_ANCHO)
        secundario(3, FILAS['c'] - 2.2, '$\\mathbf{V}_{AB} = 180\\angle{-20^\\circ}$ V', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-practica-12-3')


def esquema_practica_12_4(destinos: list[pathlib.Path]) -> None:
    """Problema de práctica 12.4: fuente en delta, delta de 18 + j12 Ω por rama e Ia = 22.5∠35° A."""
    with esquemas.dibujo() as d:
        x_t = fuente_delta(('$\\mathbf{V}_{ab}$', '$\\mathbf{V}_{bc}$', '$\\mathbf{V}_{ca}$'))
        x_1, x_2 = x_t + 11, x_t + 16
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            rotulo = '$\\mathbf{I}_a = 22.5\\angle 35^\\circ$ A' if fase == 'a' else f'$\\mathbf{{I}}_{fase}$'
            esquemas.corriente(d, (x_1 - 4, y), 'right', rotulo)
        carga_delta(x_1, x_2, '18 Ω', '$j12$ Ω')
        corrientes_de_fase_delta(d, x_1, x_2)
        secundario((x_1 + x_2) / 2, FILAS['a'] + 1.6, 'carga en delta, balanceada', fontsize=NOTA_ANCHO)
        secundario(x_t / 2, FILAS['a'] + 1.6, 'fuente en delta, secuencia abc', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-practica-12-4')


def esquema_practica_12_5(destinos: list[pathlib.Path]) -> None:
    """Problema de práctica 12.5: fuente en delta balanceada con Vab = 240∠15° V y estrella de 12 + j15 Ω."""
    with esquemas.dibujo() as d:
        x_t = fuente_delta(('$\\mathbf{V}_{ab} = 240\\angle 15^\\circ$ V', '$\\mathbf{V}_{bc}$', '$\\mathbf{V}_{ca}$'))
        x_1 = x_t + 9
        x_n = x_1 + 6
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_1 - 3, y), 'right', f'$\\mathbf{{I}}_{fase}$')
            nodo((x_1, y), fase.upper())
            rama((x_1, y), 'right', '12 Ω', '$j15$ Ω', loc='top')
        elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
        nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))
        secundario((x_1 + x_n) / 2, FILAS['a'] + 1.6, 'carga en estrella, balanceada', fontsize=NOTA_ANCHO)
        secundario(x_t / 2, FILAS['a'] + 1.6, 'fuente en delta, secuencia abc', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-practica-12-5')


def esquema_practica_12_15(destinos: list[pathlib.Path]) -> None:
    """Problema de práctica 12.15: dos wattímetros (como en la figura 12.35) y una delta de 30 − j40 Ω por rama."""
    with esquemas.dibujo() as d:
        x_w = 4
        x_1, x_2 = x_w + 8, x_w + 13
        for fase in 'abc':
            y = FILAS[fase]
            nodo((0, y), fase, loc='left', ofst=(-0.15, 0), abierto=True)
            elm.Line().right().at((0, y)).tox(x_1)
            esquemas.corriente(d, (x_w + 2.5, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        wattimetro((x_w, FILAS['a']), 'down', '$W_1$')
        wattimetro((x_w, FILAS['c']), 'up', '$W_2$')
        carga_delta(x_1, x_2, '30 Ω', '$-j40$ Ω', reactivo=elm.Capacitor)
        corrientes_de_fase_delta(d, x_1, x_2)
        secundario((x_1 + x_2) / 2, FILAS['a'] + 1.6, 'carga en delta, balanceada', fontsize=NOTA_ANCHO)
        secundario(x_w, FILAS['a'] + 1.6, '440 V de línea, secuencia abc', fontsize=NOTA_ANCHO)
    esquemas.guardar(d, destinos, 'esquema-practica-12-15')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_alimentador(destinos)
        esquema_ejemplo_12_3(destinos)
        esquema_ejemplo_12_4(destinos)
        esquema_ejemplo_12_5(destinos)
        esquema_banco_por_fase(destinos)
        esquema_banco_conexiones(destinos)
        esquema_cuatro_hilos(destinos)
        esquema_dos_wattimetros(destinos)
        esquema_practica_12_2(destinos)
        esquema_practica_12_3(destinos)
        esquema_practica_12_4(destinos)
        esquema_practica_12_5(destinos)
        esquema_practica_12_15(destinos)


def main() -> None:
    """Dibuja las cuatro gráficas y los esquemas en cada carpeta pasada como argumento."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    fasores_fase_linea(destinos)
    potencia_instantanea(destinos)
    neutro_cortado(destinos)
    componentes_simetricas(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
