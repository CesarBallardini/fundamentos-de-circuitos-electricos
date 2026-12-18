"""Gráficas y esquemas propios del capítulo 10.

Gráficas (matplotlib, a partir de los valores de los apuntes): superposición del ejemplo 10.6, barrido armónico y
diagrama unifilar de la red de tres barras.
Esquemas (schemdraw, estilo común de esquemas.py): los circuitos por fase de los ejemplos originales con la red de
tres barras.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap10.py slides/img/cap10 docs/apuntes/img/cap10
"""

import cmath
import functools
import math
import pathlib
import sys
from typing import TYPE_CHECKING, overload

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esquemas  # noqa: E402
from esquemas import elm, linea, nodo, ohm  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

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

# Red de tres barras de los ejemplos originales (132 kV, 50 Hz, ohmios por fase).
Z_KM = complex(0.12, 0.40)
LINEAS = {(0, 1): 80 * Z_KM, (0, 2): 120 * Z_KM, (1, 2): 50 * Z_KM}
X_GENERADOR = 25.0
X_RED_EXTERNA = 8.0
Z_CARGA = complex(200, 60)
B_BANCO = 1e-3

# Un instante o una grilla de instantes: las funciones del tiempo de este capítulo aceptan los dos y devuelven
# un valor o una grilla de valores.
type Tiempo = float | npt.NDArray[np.float64]


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def extremo(
    funcion: Callable[[float], float], inferior: float, superior: float, signo: float = 1.0, pasos: int = 200
) -> tuple[float, float]:
    """Busca por sección áurea el máximo (signo 1) o el mínimo (signo -1) de una función unimodal en un intervalo."""
    razon = (math.sqrt(5) - 1) / 2
    a, b = inferior, superior
    for _ in range(pasos):
        c = b - razon * (b - a)
        d = a + razon * (b - a)
        if signo * funcion(c) > signo * funcion(d):
            b = d
        else:
            a = c
    x = (a + b) / 2
    return x, funcion(x)


def superposicion(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 10.6 del libro: las tres componentes de v_o y su suma en un período común de 2 pi s."""
    v_2 = 10 / (1 + 4j + (-5j * 4) / (4 - 5j))
    v_3 = 10j / (10j + 1 + (-2j * 4) / (4 - 2j)) * (-2j)

    # v_o se evalúa en la grilla, para la gráfica, y en instantes sueltos, dentro de extremo().
    @overload
    def v_o(t: float) -> float: ...
    @overload
    def v_o(t: npt.NDArray[np.float64]) -> npt.NDArray[np.float64]: ...
    def v_o(t: Tiempo) -> Tiempo:
        return -1 + abs(v_2) * np.cos(2 * t + cmath.phase(v_2)) + abs(v_3) * np.cos(5 * t + cmath.phase(v_3))

    t = np.linspace(0, 2 * math.pi, 20001)
    muestras = v_o(t)
    k_max, k_min = int(np.argmax(muestras)), int(np.argmin(muestras))
    paso = t[1] - t[0]
    t_max, v_max = extremo(v_o, t[k_max] - paso, t[k_max] + paso, 1.0)
    t_min, v_min = extremo(v_o, t[k_min] - paso, t[k_min] + paso, -1.0)
    print(f'superposicion: maximo {v_max:.3f} V en t = {t_max:.4f} s; minimo {v_min:.3f} V en t = {t_min:.4f} s')

    fig, ax = plt.subplots(figsize=(12, 5.8))
    ax.plot(t, np.full_like(t, -1.0), color=TEXTO_2, lw=1.6, ls='--', label='$v_1$ (cd)')
    ax.plot(t, abs(v_2) * np.cos(2 * t + cmath.phase(v_2)), color=AZUL, lw=1.8, label='$v_2$ (2 rad/s)')
    ax.plot(t, abs(v_3) * np.cos(5 * t + cmath.phase(v_3)), color=AGUA, lw=1.8, label='$v_3$ (5 rad/s)')
    ax.plot(t, muestras, color=NARANJA, lw=3.0, label='$v_o = v_1 + v_2 + v_3$')
    ax.plot([t_max], [v_max], 'o', color=TEXTO, ms=9)
    ax.plot([t_min], [v_min], 'o', color=TEXTO, ms=9)
    ax.annotate(
        f'{v_max:.3f} V en t = {t_max:.3f} s',
        xy=(t_max, v_max),
        xytext=(0.75, 4.6),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.annotate(
        f'{v_min:.3f} V en t = {t_min:.3f} s'.replace('-', '−'),
        xy=(t_min, v_min),
        xytext=(1.2, -6.4),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.set_xlim(0, 2 * math.pi)
    ax.set_ylim(-7, 5.5)
    ax.set_xlabel('t (s)')
    ax.set_ylabel('tensión (V)')
    ax.legend(loc='upper right', fontsize=15, ncol=2)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-superposicion.png')


def y_bus(h: float, con_banco: bool = True) -> npt.NDArray[np.complex128]:
    """Matriz de admitancias de barra a la armónica h, con las fuentes de tensión apagadas."""
    y = np.zeros((3, 3), dtype=complex)
    for (i, j), z in LINEAS.items():
        y_linea = 1 / complex(z.real, z.imag * h)
        y[i, i] += y_linea
        y[j, j] += y_linea
        y[i, j] -= y_linea
        y[j, i] -= y_linea
    y[0, 0] += 1 / (1j * X_GENERADOR * h)
    y[2, 2] += 1 / (1j * X_RED_EXTERNA * h)
    y[1, 1] += 1 / complex(Z_CARGA.real, Z_CARGA.imag * h)
    if con_banco:
        y[1, 1] += 1j * B_BANCO * h
    return y


def z_barra_2(h: float, con_banco: bool = True) -> float:
    """Módulo de la impedancia vista desde la barra 2 a la armónica h."""
    return abs(np.linalg.inv(y_bus(h, con_banco))[1, 1])


def barrido_armonico(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la armónica: impedancia vista desde la barra 2 en función del orden armónico."""
    h = np.linspace(1, 15, 2801)
    con = np.array([z_barra_2(x) for x in h])
    sin = np.array([z_barra_2(x, False) for x in h])
    k = int(np.argmax(con))
    h_res, z_res = extremo(z_barra_2, h[k - 1], h[k + 1], 1.0)
    z5_con, z5_sin = z_barra_2(5), z_barra_2(5, False)
    print(
        f'barrido: resonancia en h = {h_res:.3f} ({50 * h_res:.1f} Hz), {z_res:.1f} ohm; '
        f'h = 5: {z5_con:.2f} ohm con banco y {z5_sin:.2f} ohm sin banco; '
        f'h = 1: {con[0]:.2f} y {sin[0]:.2f} ohm; h = 15: {con[-1]:.1f} y {sin[-1]:.1f} ohm'
    )

    fig, ax = plt.subplots(figsize=(12, 5.8))
    ax.plot(h, con, color=NARANJA, lw=3.0, label='con el banco de 1 mS')
    ax.plot(h, sin, color=AZUL, lw=2.6, label='sin el banco')
    ax.axvline(5, color=TEXTO_2, lw=1.2, ls='--')
    ax.plot([5, 5], [z5_con, z5_sin], 'o', color=TEXTO, ms=8)
    ax.plot([h_res], [z_res], 'o', color=NARANJA, ms=10)
    ax.annotate(
        f'h = {h_res:.2f} ({50 * h_res:.1f} Hz): {z_res:.1f} Ω',
        xy=(h_res, z_res),
        xytext=(9.4, 1080),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.annotate(
        f'{z5_con:.1f} Ω',
        xy=(5, z5_con),
        xytext=(2.3, 330),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.annotate(
        f'{z5_sin:.1f} Ω',
        xy=(5, z5_sin),
        xytext=(5.6, 20),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.text(5.1, 880, 'quinta\narmónica', fontsize=16, color=TEXTO_2, ha='left', va='top')
    ax.set_xlim(1, 15)
    ax.set_ylim(0, 1300)
    ax.set_xticks(range(1, 16))
    ax.set_xlabel('orden armónico h (frecuencia = 50 h Hz)')
    ax.set_ylabel('$|\\mathbf{Z}_{22}|$ (Ω)')
    ax.legend(loc='center right', fontsize=17)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-barrido-armonico.png')


def fuente(ax: Axes, x: float, y: float, radio: float = 0.32) -> None:
    """Dibuja una fuente de tensión senoidal: un círculo con una onda adentro."""
    ax.add_patch(Circle((x, y), radio, fill=False, color=TEXTO, lw=2.2))
    u = np.linspace(-0.6, 0.6, 60) * radio
    ax.plot(x + u, y + 0.35 * radio * np.sin(u / radio * math.pi / 0.6), color=TEXTO, lw=2.0)


def red_tres_barras(destinos: list[pathlib.Path]) -> None:
    """Diagrama unifilar de la red de tres barras de los ejemplos originales, con sus datos."""
    fig, ax = plt.subplots(figsize=(12, 4.9))
    ax.set_xlim(0, 12)
    ax.set_ylim(0.3, 5.2)
    ax.set_aspect('equal')
    ax.axis('off')
    barras = {1: (3.6, 4.4), 2: (6.0, 1.9), 3: (8.4, 4.4)}
    # Líneas entre barras, con su longitud e impedancia serie.
    for i, j in LINEAS:
        (x1, y1), (x2, y2) = barras[i + 1], barras[j + 1]
        ax.plot([x1, x2], [y1, y2], color=AZUL, lw=3.0, zorder=1)
    ax.text(6.0, 4.62, '1-3: 120 km, 14.4 + j48 Ω', ha='center', va='bottom', fontsize=17, color=AZUL)
    ax.text(4.45, 3.0, '1-2: 80 km\n9.6 + j32 Ω', ha='right', va='center', fontsize=17, color=AZUL)
    ax.text(7.55, 3.0, '2-3: 50 km\n6 + j20 Ω', ha='left', va='center', fontsize=17, color=AZUL)
    # Barras: trazos gruesos horizontales.
    for k, (x, y) in barras.items():
        ax.plot([x - 0.55, x + 0.55], [y, y], color=TEXTO, lw=7, solid_capstyle='butt', zorder=3)
        lado = -1 if k == 1 else 1
        ax.text(
            x + lado * 0.65,
            y,
            str(k),
            fontsize=22,
            fontweight='bold',
            color=TEXTO,
            va='center',
            ha='right' if lado < 0 else 'left',
        )
    # Generador en la barra 1 y red externa en la barra 3: fuente detrás de una reactancia.
    for k, lado, rotulo in (
        (1, -1, 'generador\n$\\mathbf{E}_G = 112\\angle 6°$ kV\ndetrás de j25 Ω'),
        (3, 1, 'red externa\n$\\mathbf{E}_R = 108\\angle 0°$ kV\ndetrás de j8 Ω'),
    ):
        x, y = barras[k]
        xf = x + lado * 1.55
        ax.plot([x + lado * 0.3, x + lado * 0.3, xf - lado * 0.32], [y, y - 0.9, y - 0.9], color=TEXTO, lw=2.0)
        fuente(ax, xf, y - 0.9)
        ax.text(xf, y - 1.38, rotulo, ha='center', va='top', fontsize=16, color=TEXTO)
    # Carga y banco en la barra 2.
    x, y = barras[2]
    ax.annotate(
        '', xy=(x - 0.3, y - 0.95), xytext=(x - 0.3, y), arrowprops={'arrowstyle': '-|>', 'lw': 2.2, 'color': TEXTO}
    )
    ax.text(x - 0.45, y - 0.7, 'carga\n200 + j60 Ω', ha='right', va='center', fontsize=16, color=TEXTO)
    ax.plot([x + 0.3, x + 0.3], [y, y - 0.55], color=NARANJA, lw=2.2)
    for yc in (y - 0.55, y - 0.7):
        ax.plot([x + 0.08, x + 0.52], [yc, yc], color=NARANJA, lw=3.0)
    ax.plot([x + 0.3, x + 0.3], [y - 0.7, y - 1.0], color=NARANJA, lw=2.2)
    ax.text(x + 0.65, y - 0.62, 'banco\nj1 mS', ha='left', va='center', fontsize=16, color=NARANJA)
    ax.text(
        11.9,
        0.35,
        'datos supuestos; 132 kV, 50 Hz, por fase, valores de pico',
        ha='right',
        va='bottom',
        fontsize=14,
        color=TEXTO_2,
    )
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-red-tres-barras.png')


# Los esquemas de este capítulo son anchos y se muestran a todo el ancho: sus textos secundarios, a 20 pt.
secundario = functools.partial(esquemas.secundario, fontsize=20)


def fuente_detras_de_reactancia(x: float, piso: float, alto: float, fem: str, reactancia: str, lado: str) -> None:
    """Una fuente de tensión (+ arriba) en serie con su reactancia, de la tierra (piso) a la barra (alto).

    lado = 'izquierda' pone los rótulos a la izquierda del tramo vertical; 'derecha', a la derecha.
    """
    loc = 'top' if lado == 'izquierda' else 'bot'
    elm.Line().up().at((x, piso)).length(0.5)
    elm.SourceV().up().label(fem, loc=loc, ofst=0.3)
    elm.Line().up().length(0.5)
    elm.Inductor().up().label(reactancia, loc=loc, ofst=0.3)
    elm.Line().up().toy(alto)


def red_por_fase(h: int) -> None:
    """La red de tres barras por fase a la armónica h, en el dibujo actual.

    Con h = 1 las dos fuentes de tensión están encendidas; con h > 1 están en corto (sólo quedan sus reactancias) y
    una fuente de corriente inyecta la armónica en la barra 2. Las reactancias inductivas se multiplican por h y la
    susceptancia del banco también; las resistencias no cambian.
    """
    x1, x2, alto, piso, arriba = 0, 9, 0, -8, 3.5
    # Con la fuente de corriente armónica, la barra 3 se corre a la derecha para dejarle lugar al rótulo.
    x3 = 18 if h == 1 else 21
    # Tierra común de las fuentes, la carga y el banco.
    elm.Line().right().at((x1, piso)).tox(x3)
    elm.Ground().at((x2 - 3, piso))
    # Líneas 1-2 y 2-3 sobre la fila de las barras; la 1-3, por arriba.
    z12, z13, z23 = LINEAS[(0, 1)], LINEAS[(0, 2)], LINEAS[(1, 2)]
    elm.Line().right().at((x1, alto)).length(0.5)
    linea('right', ohm(z12.real), ohm(z12.imag * h, True))
    elm.Line().right().tox(x2)
    linea('right', ohm(z23.real), ohm(z23.imag * h, True))
    elm.Line().right().tox(x3)
    elm.Line().up().at((x1, alto)).toy(arriba)
    elm.Line().right().length(2.5)
    linea('right', ohm(z13.real), ohm(z13.imag * h, True))
    elm.Line().right().tox(x3)
    elm.Line().down().toy(alto)
    secundario(x3 / 2, arriba - 1.0, 'línea 1-3, 120 km')
    secundario(x2 / 2, alto - 1.0, 'línea 1-2, 80 km')
    secundario((x2 + x3) / 2, alto - 1.0, 'línea 2-3, 50 km')
    # Generador en la barra 1 y red externa en la barra 3: fuente y reactancia, o sólo la reactancia.
    if h == 1:
        fuente_detras_de_reactancia(x1, piso, alto, '$\\mathbf{E}_G$ = 112∠6° kV', ohm(X_GENERADOR, True), 'izquierda')
        fuente_detras_de_reactancia(x3, piso, alto, '$\\mathbf{E}_R$ = 108∠0° kV', ohm(X_RED_EXTERNA, True), 'derecha')
        secundario(x1 - 2.6, piso + 1.0, 'generador')
        secundario(x3 + 2.7, piso + 1.0, 'red externa')
    else:
        for x, reactancia, loc in ((x1, X_GENERADOR, 'top'), (x3, X_RED_EXTERNA, 'bot')):
            elm.Line().down().at((x, alto)).length(2)
            elm.Inductor().down().label(ohm(reactancia * h, True), loc=loc, ofst=0.3)
            elm.Line().down().toy(piso)
        secundario(x1 - 2.2, piso + 2.4, 'generador,')
        secundario(x1 - 2.2, piso + 1.7, 'fem en corto')
        secundario(x3 + 2.3, piso + 2.4, 'red externa,')
        secundario(x3 + 2.3, piso + 1.7, 'fem en corto')
    # Carga (200 Ω y jX en serie) y banco de capacitores en la barra 2.
    xc, xb = x2 - 1.2, x2 + 1.6
    elm.Line().down().at((x2, alto)).length(1.8)
    elm.Line().left().tox(xc)
    elm.Resistor().down().label(ohm(Z_CARGA.real), loc='top', ofst=0.2)
    elm.Inductor().down().label(ohm(Z_CARGA.imag * h, True), loc='top', ofst=0.3)
    elm.Line().down().toy(piso)
    elm.Line().right().at((x2, alto - 1.8)).tox(xb)
    elm.Line().down().length(1.0)
    elm.Capacitor().down().label(f'$j{B_BANCO * 1000 * h:g}$ mS', loc='bot', ofst=0.4)
    elm.Line().down().toy(piso)
    elm.Dot().at((x2, alto - 1.8))
    secundario(xc - 1.5, piso + 3.0, 'carga')
    secundario(xb + 1.5, piso + 2.6, 'banco')
    if h > 1:
        # La carga no lineal inyecta la corriente armónica en la barra 2.
        xh = x2 + 4.6
        elm.Line().right().at((xb, alto - 1.8)).tox(xh)
        elm.Dot().at((xb, alto - 1.8))
        elm.Dot().at((xb, piso))
        elm.Line().down().at((xh, alto - 1.8)).length(1.0)
        elm.SourceI().down().reverse().label('$\\mathbf{I}_h$ = 25∠0° A', loc='bot', ofst=0.3)
        elm.Line().down().toy(piso)
        secundario(xh + 2.0, piso + 1.9, 'rectificador,')
        secundario(xh + 2.0, piso + 1.2, f'{50 * h} Hz')
    nodo((x1, alto), '1', loc='left', ofst=(-0.25, 0.35))
    nodo((x2, alto), '2', ofst=(0, 0.15))
    nodo((x3, alto), '3', loc='right', ofst=(0.25, 0.35))
    nodo((x2 - 3, piso), '0', loc='bot', ofst=(0.5, -0.1))


def esquema_red_tres_barras(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 10.2: la red de tres barras por fase, con fuentes, líneas, carga y banco."""
    with esquemas.dibujo() as d:
        red_por_fase(1)
    esquemas.guardar(d, destinos, 'esquema-red-tres-barras')


def esquema_quinta_armonica(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 10.4: la misma red a 250 Hz, con la corriente armónica en la barra 2."""
    with esquemas.dibujo() as d:
        red_por_fase(5)
    esquemas.guardar(d, destinos, 'esquema-quinta-armonica')


def bornes_barra(d: schemdraw.Drawing, x: float, alto: float, desde: float) -> None:
    """Los bornes de la barra 1 en x (arriba) y la tierra (abajo), con la tensión V_1 y la corriente I_G hacia la red.

    desde es la abscisa donde arranca el tramo recto sobre el que se dibuja la flecha de I_G.
    """
    elm.Dot(open=True).at((x, alto))
    elm.Dot(open=True).at((x, 0))
    elm.Gap().down().at((x, alto)).toy(0).label(('+', '$\\mathbf{V}_1$', '−'), loc='bot', color=AZUL, ofst=0.2)
    esquemas.corriente(d, (desde, alto), 'right', '$\\mathbf{I}_G$')
    secundario(x + 0.9, alto + 0.6, 'barra 1')


def esquema_generador_norton(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 10.5: el generador en sus formas de Thevenin y de Norton, desde la barra 1."""
    alto = 4.5
    with esquemas.dibujo() as d:
        # Margen extra: el rótulo «barra 1» de la derecha es lo que fija el borde derecho del dibujo.
        d.config(margin=0.5)
        # Forma serie: fuente de tensión (+ arriba) y reactancia j25 Ω.
        elm.Line().up().at((0, 0)).length(0.75)
        elm.SourceV().up().label('$\\mathbf{E}_G$ = 112∠6° kV', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        elm.Line().right().length(0.5)
        elm.Inductor().right().label('$j25$ Ω')
        elm.Line().right().tox(5.5)
        elm.Line().left().at((5.5, 0)).tox(0)
        bornes_barra(d, 5.5, alto, 3.8)
        secundario(2.75, alto + 1.6, 'forma de Thevenin')
        elm.Label().at((9.0, alto / 2)).label('$\\Longleftrightarrow$', fontsize=30)
        # Forma paralelo: fuente de corriente (flecha hacia arriba) y la misma reactancia a tierra.
        x0, xl, xb = 16.5, 19.5, 23
        elm.Line().up().at((x0, 0)).length(0.75)
        elm.SourceI().up().label('$\\mathbf{I}_N$ = 4480∠−84° A', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        elm.Line().right().tox(xb)
        elm.Line().down().at((xl, alto)).length(0.75)
        elm.Inductor().down().label('$j25$ Ω', loc='bot', ofst=0.3)
        elm.Line().down().toy(0)
        esquemas.corriente(d, (xl, alto - 0.3), 'down', '$\\mathbf{V}_1/j25$', loc='bot')
        elm.Dot().at((xl, alto))
        elm.Dot().at((xl, 0))
        elm.Line().left().at((xb, 0)).tox(x0)
        bornes_barra(d, xb, alto, xl + 0.6)
        secundario((x0 + xb) / 2, alto + 1.6, 'forma de Norton')
    esquemas.guardar(d, destinos, 'esquema-generador-norton')


def esquema_thevenin_barra(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 10.6: el equivalente de Thevenin de la barra 2, con la falla y la carga nueva."""
    alto, xn, xf, xc = 6, 8.5, 10, 15
    with esquemas.dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        elm.SourceV().up().label('$\\mathbf{V}_{\\mathrm{Th}}$ = 106.27∠−2.84° kV', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        elm.Line().right().length(0.5)
        elm.Resistor().right().label('5.1157 Ω')
        elm.Line().right().length(0.5)
        elm.Inductor().right().label('$j17.8007$ Ω')
        elm.Line().right().tox(xc)
        secundario(3.5, alto + 1.5, 'impedancia de Thevenin, $Z_{22}$ de $\\mathbf{Z}_{\\mathrm{bus}}$')
        nodo((xn, alto), '2')
        # b) Cortocircuito franco en la barra: un interruptor que se cierra a tierra.
        elm.Line().down().at((xf, alto)).length(1.5)
        elm.Switch(action='close').down()
        elm.Line().down().toy(0)
        esquemas.corriente(d, (xf, alto - 0.3), 'down', '$\\mathbf{I}_{cc}$', loc='bot')
        elm.Dot().at((xf, alto))
        secundario(xf + 1.5, 1.6, 'b) falla')
        # c) Carga nueva de 400 + j120 Ω.
        elm.Resistor().down().at((xc, alto)).label('400 Ω', loc='bot', ofst=0.2)
        elm.Inductor().down().label('$j120$ Ω', loc='bot', ofst=0.3)
        secundario(xc + 2.0, alto + 0.6, 'c) carga nueva')
        elm.Line().left().at((xc, 0)).tox(0)
        elm.Dot().at((xf, 0))
        elm.Ground().at((4.5, 0))
        secundario(-3.9, 1.2, 'red vista desde la barra 2')
    esquemas.guardar(d, destinos, 'esquema-thevenin-barra')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_red_tres_barras(destinos)
        esquema_quinta_armonica(destinos)
        esquema_generador_norton(destinos)
        esquema_thevenin_barra(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    superposicion(destinos)
    barrido_armonico(destinos)
    red_tres_barras(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
