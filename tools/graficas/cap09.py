"""Gráficas y esquemas propios del capítulo 9.

Gráficas (matplotlib, a partir de los valores de los apuntes): fasor giratorio, dos barras, banco y desfasador.
Esquemas (schemdraw, estilo común de esquemas.py): el inductor del ejemplo 9.8 y los circuitos de los ejemplos
originales (dos barras, línea de 80 km, banco de capacitores y transformador desfasador).

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap09.py slides/img/cap09 docs/apuntes/img/cap09
"""

import cmath
import math
import pathlib
import sys
from typing import TYPE_CHECKING

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Arc, FancyArrowPatch  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esquemas  # noqa: E402
from esquemas import elm, nodo, secundario  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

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
        'font.size': 20,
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

# Red de 50 Hz de los ejemplos originales (valores de pico).
OMEGA_RED = 2 * math.pi * 50
PERIODO_MS = 20.0
V_A_KV = math.sqrt(2) * 132 / math.sqrt(3)
V_B_KV = cmath.rect(105.2, math.radians(-12))
Z_LINEA_1 = complex(9.6, 32)
Z_LINEA_2 = 1.5 * Z_LINEA_1
I_CONSUMO = cmath.rect(1000, math.radians(-10))
LIMITE_LINEA_1 = 550.0


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def flecha(ax: Axes, origen: complex, fin: complex, color: str, ancho: float = 3.0) -> None:
    """Dibuja un fasor como flecha entre dos puntos del plano complejo."""
    ax.add_patch(
        FancyArrowPatch(
            (origen.real, origen.imag),
            (fin.real, fin.imag),
            arrowstyle='-|>',
            mutation_scale=26,
            color=color,
            lw=ancho,
            shrinkA=0,
            shrinkB=0,
        )
    )


def plano_complejo(ax: Axes, limites_re: tuple[float, float], limites_im: tuple[float, float]) -> None:
    """Prepara unos ejes con la misma escala en Re e Im y los ejes coordenados marcados."""
    ax.set_xlim(*limites_re)
    ax.set_ylim(*limites_im)
    ax.set_aspect('equal')
    ax.axhline(0, color=TEXTO_2, lw=1.2)
    ax.axvline(0, color=TEXTO_2, lw=1.2)
    ax.set_xlabel('Re')
    ax.set_ylabel('Im')


def fasor_giratorio(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la barra B: la flecha V e^{jωt} gira y su parte real es v_B(t)."""
    amplitud_kv = abs(V_B_KV)
    fase_rad = cmath.phase(V_B_KV)
    t_marca_ms = 2.0
    giro_rad = OMEGA_RED * t_marca_ms / 1000
    v_0 = amplitud_kv * math.cos(fase_rad)
    v_marca = amplitud_kv * math.cos(giro_rad + fase_rad)
    # Máximo exacto: ωt + φ = 0.
    t_pico_ms = -fase_rad / OMEGA_RED * 1000
    print(
        f'fasor giratorio: v(0) = {v_0:.2f} kV, v({t_marca_ms:.0f} ms) = {v_marca:.2f} kV, '
        f'pico {amplitud_kv:.1f} kV en {t_pico_ms:.3f} ms'
    )

    fig, (ax_p, ax_t) = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw={'width_ratios': [1, 1.45]})
    plano_complejo(ax_p, (-125, 125), (-125, 125))
    ax_p.grid(False)
    angulos = np.linspace(0, 2 * math.pi, 400)
    ax_p.plot(amplitud_kv * np.cos(angulos), amplitud_kv * np.sin(angulos), color=GRILLA, lw=2)
    punta_0 = cmath.rect(amplitud_kv, fase_rad)
    punta_t = cmath.rect(amplitud_kv, fase_rad + giro_rad)
    flecha(ax_p, 0j, punta_0, AZUL)
    flecha(ax_p, 0j, punta_t, NARANJA)
    for punta, color in ((punta_0, AZUL), (punta_t, NARANJA)):
        ax_p.plot([punta.real, punta.real], [punta.imag, 0], color=color, lw=1.5, ls='--')
        ax_p.plot([punta.real], [0], 'o', color=color, ms=8)
    ax_p.text(punta_0.real - 4, punta_0.imag - 10, '$t = 0$', ha='right', va='top', fontsize=18, color=AZUL)
    ax_p.text(55, 58, '$t = 2$ ms', ha='center', va='bottom', fontsize=18, color=NARANJA)
    ax_p.add_patch(
        FancyArrowPatch(
            (cmath.rect(80, math.radians(105)).real, cmath.rect(80, math.radians(105)).imag),
            (cmath.rect(80, math.radians(165)).real, cmath.rect(80, math.radians(165)).imag),
            connectionstyle='arc3,rad=0.35',
            arrowstyle='-|>',
            mutation_scale=20,
            color=TEXTO_2,
            lw=1.5,
        )
    )
    ax_p.text(-45, 28, '$\\omega$', fontsize=20, color=TEXTO_2)
    ax_p.set_xticks([-100, 0, 100])
    ax_p.set_yticks([-100, 0, 100])
    ax_p.set_title('$\\mathbf{V}_B\\,e^{j\\omega t}$ (kV)', fontsize=19, color=TEXTO)

    t_ms = np.linspace(0, 25, 1000)
    v_kv = amplitud_kv * np.cos(OMEGA_RED * t_ms / 1000 + fase_rad)
    ax_t.plot(t_ms, v_kv, color=TEXTO, lw=2.5)
    ax_t.axhline(0, color=TEXTO_2, lw=1)
    ax_t.plot([0], [v_0], 'o', color=AZUL, ms=9)
    ax_t.plot([t_marca_ms], [v_marca], 'o', color=NARANJA, ms=9)
    ax_t.annotate(
        f'{v_0:.2f} kV',
        xy=(0, v_0),
        xytext=(7, 30),
        fontsize=18,
        color=AZUL,
        arrowprops={'arrowstyle': '-', 'color': AZUL, 'lw': 1},
    )
    ax_t.annotate(
        f'{v_marca:.2f} kV',
        xy=(t_marca_ms, v_marca),
        xytext=(7, 72),
        fontsize=18,
        color=NARANJA,
        arrowprops={'arrowstyle': '-', 'color': NARANJA, 'lw': 1},
    )
    ax_t.set_xlim(0, 25)
    ax_t.set_ylim(-125, 125)
    ax_t.set_xticks([0, 5, 10, 15, 20, 25])
    ax_t.set_yticks([-100, 0, 100])
    ax_t.set_xlabel('$t$ (ms)')
    ax_t.set_title('$v_B(t) = \\mathrm{Re}(\\mathbf{V}_B\\,e^{j\\omega t})$ (kV)', fontsize=19, color=TEXTO)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-fasor-giratorio.png')


def dos_barras(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la barra: V_A, V_B y la diferencia que queda aplicada a la línea."""
    v_a = complex(V_A_KV, 0)
    diferencia = v_a - V_B_KV
    print(
        f'dos barras: V_A = {V_A_KV:.2f} kV, V_A - V_B = {abs(diferencia):.2f} kV '
        f'a {math.degrees(cmath.phase(diferencia)):.2f} grados'
    )
    fig, ax = plt.subplots(figsize=(11, 4.6))
    plano_complejo(ax, (-8, 142), (-34, 12))
    ax.grid(False)
    flecha(ax, 0j, v_a, AZUL)
    flecha(ax, 0j, V_B_KV, NARANJA)
    flecha(ax, V_B_KV, v_a, AGUA)
    ax.add_patch(Arc((0, 0), 90, 90, theta1=-12, theta2=0, color=TEXTO_2, lw=1.5))
    ax.text(47, -5.2, '$\\delta = 12^\\circ$', fontsize=19, color=TEXTO_2, va='center')
    ax.text(60, 2.2, '$\\mathbf{V}_A = 107.78\\angle 0^\\circ$', fontsize=19, color=AZUL)
    ax.text(10, -19.5, '$\\mathbf{V}_B = 105.2\\angle -12^\\circ$', fontsize=19, color=NARANJA, rotation=-12)
    ax.text(
        108,
        -6,
        f'$\\mathbf{{V}}_A - \\mathbf{{V}}_B$\n'
        f'$= {abs(diferencia):.2f}\\angle {math.degrees(cmath.phase(diferencia)):.2f}^\\circ$',
        fontsize=19,
        color=AGUA,
        ha='left',
        va='top',
    )
    ax.set_xticks([0, 50, 100])
    ax.set_yticks([-20, 0])
    ax.set_xlabel('Re (kV)')
    ax.set_ylabel('Im (kV)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-dos-barras.png')


def banco(destinos: list[pathlib.Path]) -> None:
    """Ejemplo del banco: corrientes de la carga, del banco y del alimentador, referidas a la tensión de fase."""
    v_m = math.sqrt(2) * 13_200 / math.sqrt(3)
    i_carga = v_m / complex(40, 30)
    i_banco = v_m * 1j * 0.012
    i_alim = i_carga + i_banco
    print(
        f'banco: I_carga = {abs(i_carga):.1f} A a {math.degrees(cmath.phase(i_carga)):.2f} grados, '
        f'I_banco = {abs(i_banco):.1f} A, I_alim = {i_alim.real:.1f} {i_alim.imag:+.1e}j A'
    )
    fig, ax = plt.subplots(figsize=(7.2, 5.4))
    plano_complejo(ax, (-20, 265), (-170, 45))
    ax.grid(False)
    flecha(ax, 0j, complex(250, 0), TEXTO_2, ancho=1.5)
    ax.text(252, 6, '$\\mathbf{V}$', fontsize=20, color=TEXTO_2, ha='right', va='bottom')
    flecha(ax, 0j, i_carga, NARANJA)
    flecha(ax, i_carga, i_alim, AGUA)
    flecha(ax, 0j, i_alim, AZUL)
    ax.text(0, -163, '$\\mathbf{I}_{\\mathrm{carga}} = 215.6\\angle -36.87^\\circ$', fontsize=19, color=NARANJA)
    ax.text(182, -75, '$\\mathbf{I}_{\\mathrm{banco}}$\n$= j129.3$', fontsize=19, color=AGUA)
    ax.text(5, 12, '$\\mathbf{I}_{\\mathrm{alim}} = 172.4\\angle 0^\\circ$', fontsize=19, color=AZUL)
    ax.set_xticks([0, 100, 200])
    ax.set_yticks([-100, 0])
    ax.set_xlabel('Re (A)')
    ax.set_ylabel('Im (A)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-banco.png')


def corrientes_lineas(alfa_grados: float) -> tuple[complex, complex]:
    """Corrientes de las dos líneas en paralelo con un desfasador ideal de ángulo alfa al comienzo de la línea 2."""
    suma = Z_LINEA_1 + Z_LINEA_2
    i_circ = V_A_KV * 1000 * (cmath.exp(1j * math.radians(alfa_grados)) - 1) / suma
    i_1 = Z_LINEA_2 / suma * I_CONSUMO - i_circ
    i_2 = Z_LINEA_1 / suma * I_CONSUMO + i_circ
    return i_1, i_2


def biseccion(funcion: Callable[[float], float], inferior: float, superior: float) -> float:
    """Raíz de una función continua que cambia de signo entre los dos extremos."""
    f_inferior = funcion(inferior)
    for _ in range(80):
        medio = (inferior + superior) / 2
        f_medio = funcion(medio)
        if (f_medio > 0) == (f_inferior > 0):
            inferior, f_inferior = medio, f_medio
        else:
            superior = medio
    return (inferior + superior) / 2


def desfasador(destinos: list[pathlib.Path]) -> None:
    """Ejemplo del transformador desfasador: módulo de las corrientes de línea en función de alfa."""
    alfa_grados = np.linspace(-4, 10, 600)
    modulos = np.array([[abs(i) for i in corrientes_lineas(a)] for a in alfa_grados])
    alfa_limite = biseccion(lambda a: abs(corrientes_lineas(a)[0]) - LIMITE_LINEA_1, 0, 10)
    alfa_igual = biseccion(lambda a: abs(corrientes_lineas(a)[0]) - abs(corrientes_lineas(a)[1]), 0, 10)
    i_igual = abs(corrientes_lineas(alfa_igual)[0])
    i_1_cuatro, i_2_cuatro = (abs(i) for i in corrientes_lineas(4))
    print(
        f'desfasador: linea 1 en el limite con alfa = {alfa_limite:.2f} grados; '
        f'reparto igual con alfa = {alfa_igual:.2f} grados, {i_igual:.1f} A; '
        f'alfa = 4: {i_1_cuatro:.1f} A y {i_2_cuatro:.1f} A'
    )
    fig, ax = plt.subplots(figsize=(11, 5.6))
    ax.plot(alfa_grados, modulos[:, 0], color=AZUL, lw=2.8, label='línea 1 (80 km)')
    ax.plot(alfa_grados, modulos[:, 1], color=NARANJA, lw=2.8, label='línea 2 (120 km)')
    ax.axhline(LIMITE_LINEA_1, color=TEXTO_2, lw=1.2, ls='--')
    ax.text(-3.9, 544, 'límite de la línea 1: 550 A', ha='left', va='top', fontsize=17, color=TEXTO)
    ax.plot([0, 0], [600, 400], 'o', color=TEXTO_2, ms=8)
    ax.plot([4, 4], [i_1_cuatro, i_2_cuatro], 'o', color=TEXTO, ms=8)
    ax.plot([alfa_igual], [i_igual], 'o', color=AGUA, ms=10)
    ax.plot([alfa_limite], [LIMITE_LINEA_1], 'o', color=AZUL, ms=9)
    ax.text(
        alfa_limite + 0.15,
        LIMITE_LINEA_1 + 6,
        f'$\\alpha = {alfa_limite:.2f}^\\circ$',
        ha='left',
        va='bottom',
        fontsize=18,
        color=AZUL,
    )
    ax.annotate(
        f'$\\alpha = {alfa_igual:.2f}^\\circ$: {i_igual:.1f} A',
        xy=(alfa_igual, i_igual),
        xytext=(5.6, 345),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.annotate(
        f'$\\alpha = 4^\\circ$: {i_1_cuatro:.1f} A y {i_2_cuatro:.1f} A',
        xy=(4, i_2_cuatro),
        xytext=(-3.8, 470),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.set_xlim(-4, 10)
    ax.set_ylim(300, 720)
    ax.set_xlabel('$\\alpha$ (grados)')
    ax.set_ylabel('corriente de pico (A)')
    ax.legend(loc='upper right', fontsize=18)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-desfasador.png')


MAS_MENOS = ('+', '', '−')
MENOS_MAS = ('−', '', '+')


def fuente_ca(x: float, abajo: float, arriba: float, rotulo: str, fasorial: bool = True) -> elm.Element:
    """Una fuente de ca vertical de abajo hacia arriba, con el + arriba y su rótulo a la izquierda.

    En el dominio fasorial es el círculo con + y − del libro; en el temporal, el círculo con la senoide y los signos
    en azul. Los conductores completan el tramo entre abajo y arriba.
    """
    elm.Line().up().at((x, abajo)).length((arriba - abajo - 3) / 2)
    if fasorial:
        fuente = elm.SourceV().up().label(rotulo, loc='top', ofst=0.3)
    else:
        fuente = elm.SourceSin().up().label(rotulo, loc='top', ofst=0.3).label(MENOS_MAS, loc='bot', color=AZUL)
    elm.Line().up().toy(arriba)
    return fuente


def esquema_inductor(destinos: list[pathlib.Path]) -> None:
    """El ejemplo 9.8 del libro, que no tiene figura: 12 cos(60t + 45°) V aplicada a un inductor de 0.1 H."""
    x1, alto = 5, 5
    with esquemas.dibujo() as d:
        fuente_ca(0, 0, alto, '$12\\cos(60t + 45^\\circ)$ V', fasorial=False)
        elm.Line().right().tox(x1)
        esquemas.corriente(d, (0.6, alto), 'right')
        elm.Line().down().length(1)
        elm.Inductor().down().label('$L = 0.1$ H', loc='bot', ofst=0.3).label(
            ('+', '$v$', '−'), loc='top', color=AZUL, ofst=0.3
        )
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
    esquemas.guardar(d, destinos, 'esquema-inductor')


def esquema_dos_barras(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 9.3: las barras A y B en los extremos de una línea, medidas por PMU."""
    xb, alto = 8, 6
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xb)
        elm.Ground().at((xb / 2, 0))
        fuente_ca(0, 0, alto, '$v_A = V_{mA}\\cos\\omega t$', fasorial=False)
        nodo((0, alto), 'A')
        elm.Line().right().length(1)
        elm.ResistorIEC().right().length(6).label(('+', '$v_A - v_B$', '−'), loc='top', color=AZUL)
        elm.Line().right().tox(xb)
        nodo((xb, alto), 'B')
        secundario(xb / 2, alto - 0.9, 'línea')
        elm.Line().down().at((xb, alto)).length(1.5)
        elm.SourceSin().down().label(
            '$v_B = 105.2\\,\\mathrm{sen}(\\omega t + 78^\\circ)$ kV', loc='bot', ofst=0.3
        ).label(MAS_MENOS, loc='top', color=AZUL)
        elm.Line().down().toy(0)
        secundario(-2.4, alto / 2 - 1.3, 'barra A: 132 kV')
        secundario(-2.4, alto / 2 - 1.9, 'entre fases, 50 Hz')
        secundario(xb + 2.2, alto / 2 - 1.3, 'barra B: medida')
        secundario(xb + 2.2, alto / 2 - 1.9, 'por una PMU')
    esquemas.guardar(d, destinos, 'esquema-dos-barras')


def esquema_linea(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 9.5: la línea corta de 80 km entre las barras A y B, como R y L en serie."""
    xb, alto = 11, 6
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xb)
        elm.Ground().at((xb / 2, 0))
        fuente_ca(0, 0, alto, '$\\mathbf{V}_A = 107.78\\angle 0^\\circ$ kV')
        nodo((0, alto), 'A')
        elm.Line().right().length(1.5)
        esquemas.corriente(d, (0.4, alto), 'right', '$\\mathbf{I}$')
        elm.Resistor().right().label('$R = 9.6$ Ω', loc='bot').label(MAS_MENOS, loc='top', color=AZUL)
        elm.Line().right().length(1)
        elm.Inductor().right().label('$jX = j32$ Ω', loc='bot').label(MAS_MENOS, loc='top', color=AZUL)
        elm.Line().right().tox(xb)
        nodo((xb, alto), 'B')
        secundario(xb / 2, alto + 1.5, 'línea de 132 kV y 80 km (modelo de línea corta)')
        elm.Line().down().at((xb, alto)).length(1.5)
        elm.SourceV().down().reverse().label('$\\mathbf{V}_B = 105.2\\angle -12^\\circ$ kV', loc='bot', ofst=0.3)
        elm.Line().down().toy(0)
    esquemas.guardar(d, destinos, 'esquema-linea')


def esquema_banco(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 9.7: carga de 40 + j30 Ω por fase con un banco de capacitores en la barra."""
    xn, xc, xr, alto = 5, 8, 12, 7.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xr)
        elm.Ground().at((xn, 0))
        fuente_ca(0, 0, alto, '$\\mathbf{V} = V_m\\angle 0^\\circ$')
        elm.Line().right().tox(xr)
        esquemas.corriente(d, (1.2, alto), 'right', '$\\mathbf{I}_{\\mathrm{alim}}$')
        secundario(2.3, alto - 0.8, 'alimentador')
        nodo((xn, alto), 'barra')
        # Banco: un capacitor por fase.
        elm.Line().down().at((xc, alto)).length(2.25)
        elm.Capacitor().down().label('$C$', loc='bot')
        elm.Line().down().toy(0)
        esquemas.corriente(d, (xc, alto - 0.3), 'down', '$\\mathbf{I}_{\\mathrm{banco}}$', loc='bot')
        secundario(xc - 1.3, alto / 2, 'banco')
        # Carga: 40 Ω en serie con j30 Ω.
        elm.Line().down().at((xr, alto)).length(1.5)
        esquemas.corriente(d, (xr, alto - 0.3), 'down', '$\\mathbf{I}_{\\mathrm{carga}}$', loc='bot')
        elm.Resistor().down().label('40 Ω', loc='bot')
        elm.Inductor().down().label('$j30$ Ω', loc='bot')
        elm.Line().down().toy(0)
        secundario(xr - 1.3, alto / 2, 'carga')
        elm.Dot().at((xc, alto))
        elm.Dot().at((xc, 0))
        secundario(-2.2, alto / 2 - 1.3, 'barra de 13.2 kV')
        secundario(-2.2, alto / 2 - 1.9, '50 Hz, por fase')
    esquemas.guardar(d, destinos, 'esquema-banco')


def esquema_desfasador(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 9.8: dos líneas en paralelo de A a B y un desfasador ideal en la línea 2."""
    xr, xb, y1, y2 = 5, 14, 5, 9.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xb)
        elm.Ground().at((xb / 2, 0))
        fuente_ca(0, 0, y1, '$\\mathbf{V}_A = 107.78\\angle 0^\\circ$ kV')
        nodo((0, y1), 'A', loc='left', ofst=(-0.2, 0))
        # Línea 1, directa de A a B.
        elm.Line().right().at((0, y1)).tox(xr)
        esquemas.corriente(d, (1.5, y1), 'right', '$\\mathbf{I}_1$')
        elm.Resistor().right().label('9.6 Ω')
        elm.Line().right().length(0.5)
        elm.Inductor().right().label('$j32$ Ω')
        elm.Line().right().tox(xb)
        secundario((xr + xb) / 2, y1 - 0.9, 'línea 1, 80 km, límite 550 A')
        # Línea 2, por arriba, con el desfasador al comienzo: inserta en serie la tensión (e^{jα} − 1)V_A, con el +
        # del lado de la línea.
        elm.Line().up().at((0, y1)).length(0.5)
        elm.SourceControlledV().up().label('$(e^{j\\alpha} - 1)\\,\\mathbf{V}_A$', loc='top', ofst=0.3)
        elm.Line().up().toy(y2)
        elm.Line().right().tox(xr)
        esquemas.corriente(d, (1.5, y2), 'right', '$\\mathbf{I}_2$')
        elm.Resistor().right().label('14.4 Ω')
        elm.Line().right().length(0.5)
        elm.Inductor().right().label('$j48$ Ω')
        elm.Line().right().tox(xb)
        elm.Line().down().toy(y1)
        secundario((xr + xb) / 2, y2 - 0.9, 'línea 2, 120 km')
        secundario(-2.6, y1 + 3.4, 'desfasador ideal')
        nodo((xb, y1), 'B', loc='right', ofst=(0.2, 0))
        elm.Line().down().at((xb, y1)).length(1.5)
        elm.SourceI().down().label('$\\mathbf{I}_L = 1000\\angle -10^\\circ$ A', loc='bot', ofst=0.3)
        elm.Line().down().toy(0)
    esquemas.guardar(d, destinos, 'esquema-desfasador')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_inductor(destinos)
        esquema_dos_barras(destinos)
        esquema_linea(destinos)
        esquema_banco(destinos)
        esquema_desfasador(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    fasor_giratorio(destinos)
    dos_barras(destinos)
    banco(destinos)
    desfasador(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
