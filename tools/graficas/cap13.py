"""Gráficas y esquemas propios del capítulo 13 a partir de los valores de los apuntes.

Gráficas (matplotlib): energía del ejemplo 13.3, ahorro del autotransformador, desfase Y-Δ y corriente circulante.
Esquemas (schemdraw, estilo común de esquemas.py): los circuitos de los ejemplos originales (alimentador visto desde
132 kV, el mismo en por unidad, autotransformador de 132/66 kV, banco Y-Δ y dos bancos en paralelo).

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap13.py slides/img/cap13 docs/apuntes/img/cap13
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

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from esquemas import corriente, dibujo, elm, nodo, secundario  # noqa: E402
from esquemas import guardar as guardar_esquema  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from matplotlib.axes import Axes
    from matplotlib.figure import Figure

AZUL = '#257de0'
AZUL_OSCURO = '#1a4f8f'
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

# Ejemplo 13.3 del libro (fasores de amplitud, omega = 4 rad/s).
OMEGA_3 = 4.0
L1_3, L2_3, M_3 = 5.0, 4.0, 2.5
R_3, C_3 = 10.0, 1 / 16
V_3 = cmath.rect(60, math.radians(30))

# Ejemplo original del autotransformador: pares de tensiones nominales (kV).
PARES_AUTO = [(132, 66), (220, 132), (500, 220), (132, 33), (132, 13.2)]

# Ejemplo original del desfase estrella-delta (tensiones en por unidad).
DESFASE_YD1 = -30.0
# Impedancia de cortocircuito de cada banco en paralelo (pu en su base), del mismo ejemplo.
UK_BANCO = 0.10


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def corrientes_ejemplo_13_3() -> tuple[complex, complex]:
    """Fasores de las corrientes de lazo del ejemplo 13.3 (amplitudes, A)."""
    z_l1 = complex(R_3, OMEGA_3 * L1_3)
    z_m = complex(0, OMEGA_3 * M_3)
    z_l2 = complex(0, OMEGA_3 * L2_3 - 1 / (OMEGA_3 * C_3))
    matriz = np.array([[z_l1, z_m], [z_m, z_l2]])
    i1, i2 = np.linalg.solve(matriz, np.array([V_3, 0]))
    return complex(i1), complex(i2)


def energia(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 13.3: energía almacenada en las bobinas acopladas, w(t) = W0 + |W2| cos(2ωt + ψ)."""
    i1, i2 = corrientes_ejemplo_13_3()
    # Con i_k = Re(I_k e^{jωt}): i_a i_b = ½ Re(I_a I_b*) + ½ Re(I_a I_b e^{j2ωt}).
    w0 = 0.25 * (L1_3 * abs(i1) ** 2 + L2_3 * abs(i2) ** 2) + 0.5 * M_3 * (i1 * i2.conjugate()).real
    w2 = 0.25 * (L1_3 * i1**2 + L2_3 * i2**2) + 0.5 * M_3 * i1 * i2
    psi = cmath.phase(w2)
    w_max, w_min = w0 + abs(w2), w0 - abs(w2)
    periodo_w = math.pi / OMEGA_3
    # Extremos exactos: 2ωt + ψ = 2π (máximo) y 3π (mínimo), dentro del primer período de w.
    t_max = ((2 * math.pi - psi) % (2 * math.pi)) / (2 * OMEGA_3)
    t_min = ((3 * math.pi - psi) % (2 * math.pi)) / (2 * OMEGA_3)
    w_1 = w0 + abs(w2) * math.cos(2 * OMEGA_3 * 1.0 + psi)
    print(
        f'energía: W0 = {w0:.3f} J, máximo {w_max:.3f} J en t = {t_max:.4f} s (+ k·{periodo_w:.4f}), '
        f'mínimo {w_min:.3f} J en t = {t_min:.4f} s, w(1 s) = {w_1:.3f} J'
    )

    t = np.linspace(0, 2, 2001)
    i1_t = np.abs(i1) * np.cos(OMEGA_3 * t + cmath.phase(i1))
    i2_t = np.abs(i2) * np.cos(OMEGA_3 * t + cmath.phase(i2))
    w = 0.5 * L1_3 * i1_t**2 + 0.5 * L2_3 * i2_t**2 + M_3 * i1_t * i2_t

    fig, ax = plt.subplots(figsize=(11, 5.8))
    ax.plot(t, w, color=AZUL, lw=2.8)
    ax.axhline(w0, color=AGUA, lw=2, ls='--')
    ax.text(0.02, w_max + 11, f'promedio (a trazos): {w0:.2f} J', color=AGUA, fontsize=18, ha='left', va='top')
    t_maximos = [t_max + k * periodo_w for k in range(3) if t_max + k * periodo_w <= 2]
    t_minimos = [t_min + k * periodo_w for k in range(3) if t_min + k * periodo_w <= 2]
    ax.plot(t_maximos, [w_max] * len(t_maximos), 'o', color=TEXTO, ms=8)
    ax.plot(t_minimos, [w_min] * len(t_minimos), 'o', color=NARANJA, ms=8)
    ax.text(t_maximos[0] + 0.04, w_max + 0.5, f'máximo {w_max:.2f} J', fontsize=18, va='bottom')
    ax.text(t_minimos[0] + 0.04, w_min - 0.5, f'mínimo {w_min:.2f} J', fontsize=18, va='top', color=NARANJA)
    ax.plot([1.0], [w_1], 's', color=AZUL_OSCURO, ms=9)
    ax.annotate(
        f'$t = 1$ s: {w_1:.2f} J',
        xy=(1.0, w_1),
        xytext=(1.12, w_1 + 12),
        fontsize=18,
        color=AZUL_OSCURO,
        arrowprops={'arrowstyle': '-', 'color': AZUL_OSCURO, 'lw': 1},
    )
    ax.set_xlim(0, 2)
    ax.set_ylim(-5, w_max + 12)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_xlabel('$t$ (s)')
    ax.set_ylabel('$w(t)$ (J)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-energia-acoplada.png')


def ahorro_autotransformador(destinos: list[pathlib.Path]) -> None:
    """Fracción de la potencia que pasa por inducción en un autotransformador, 1 − V_L/V_H."""
    relacion = np.linspace(1, 11, 500)
    fraccion = 1 - 1 / relacion
    fig, ax = plt.subplots(figsize=(11, 5.8))
    ax.plot(relacion, fraccion, color=AZUL, lw=2.8)
    desplazamientos = {
        (132, 66): (0.25, -0.09),
        (220, 132): (0.35, -0.09),
        (500, 220): (0.35, -0.02),
        (132, 33): (0.3, -0.08),
        (132, 13.2): (-1.9, -0.11),
    }
    for v_h, v_l in PARES_AUTO:
        a = v_h / v_l
        f = 1 - v_l / v_h
        print(f'autotransformador {v_h}/{v_l} kV: relación {a:.3f}, fracción por inducción {f:.3f}')
        ax.plot([a], [f], 'o', color=NARANJA, ms=9)
        dx, dy = desplazamientos[(v_h, v_l)]
        ax.text(a + dx, f + dy, f'{v_h}/{v_l:g} kV: {f:.2f}', fontsize=17, color=TEXTO)
    ax.set_xlim(1, 11)
    ax.set_ylim(0, 1.0)
    ax.set_xticks([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel('relación de tensiones $V_H/V_L$')
    ax.set_ylabel('$S_{\\mathrm{devanado}}/S$')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-ahorro-autotransformador.png')


def flecha(
    ax: Axes, z: complex, color: str, etiqueta: str, desplazamiento: tuple[float, float], lw: float = 3.0
) -> None:
    """Dibuja un fasor desde el origen con su rótulo."""
    ax.annotate(
        '',
        xy=(z.real, z.imag),
        xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': color, 'lw': lw, 'mutation_scale': 22},
    )
    ax.text(z.real + desplazamiento[0], z.imag + desplazamiento[1], etiqueta, color=color, fontsize=19)


def desfase_yd(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original: tensiones de línea de AT y de BT de un banco Yd1, en por unidad."""
    a = cmath.rect(1, math.radians(120))
    v_an = 1 / math.sqrt(3) + 0j
    tensiones_at = {'AB': v_an * (1 - a**2), 'BC': v_an * (a**2 - a), 'CA': v_an * (a - 1)}
    giro = cmath.rect(1, math.radians(DESFASE_YD1))
    tensiones_bt = {k.lower(): v * giro for k, v in tensiones_at.items()}
    for k, v in tensiones_at.items():
        v_bt = tensiones_bt[k.lower()]
        print(
            f'Yd1: V_{k} = {abs(v):.3f}∠{math.degrees(cmath.phase(v)):.1f}° pu, '
            f'V_{k.lower()} = {abs(v_bt):.3f}∠{math.degrees(cmath.phase(v_bt)):.1f}° pu'
        )

    fig, ax = plt.subplots(figsize=(8.6, 8.6))
    ax.set_aspect('equal')
    ax.axhline(0, color=TEXTO_2, lw=1)
    ax.axvline(0, color=TEXTO_2, lw=1)
    desplazamientos_at = {'AB': (0.03, 0.04), 'BC': (0.04, -0.06), 'CA': (-0.14, 0.07)}
    desplazamientos_bt = {'ab': (0.04, -0.09), 'bc': (-0.26, -0.13), 'ca': (-0.30, 0.04)}
    for k, v in tensiones_at.items():
        flecha(ax, v, AZUL, f'$\\mathbf{{V}}_{{{k}}}$', desplazamientos_at[k])
    for k, v in tensiones_bt.items():
        flecha(ax, v * 0.82, NARANJA, f'$\\mathbf{{V}}_{{{k}}}$', desplazamientos_bt[k], lw=2.6)
    # Arco de 30° entre V_AB y V_ab.
    angulos = np.radians(np.linspace(0, 30, 50))
    ax.plot(0.42 * np.cos(angulos), 0.42 * np.sin(angulos), color=TEXTO, lw=1.5)
    ax.text(0.45, 0.1, '30°', fontsize=19, color=TEXTO)
    ax.text(-1.15, -1.12, 'azul: AT (132 kV)\nnaranja: BT (13.2 kV)', fontsize=16, color=TEXTO_2, va='bottom')
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-desfase-yd.png')


def corriente_circulante(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original: corriente que circula en vacío entre dos bancos en paralelo con desfases distintos."""
    z_serie = 2 * UK_BANCO
    desfase = np.linspace(0, 35, 701)
    corriente = 2 * np.sin(np.radians(desfase) / 2) / z_serie
    i_30 = 2 * math.sin(math.radians(30) / 2) / z_serie
    # Desfase exacto con el que circula la corriente nominal (1 pu): 2 sen(θ/2) = z_serie.
    theta_nominal = math.degrees(2 * math.asin(z_serie / 2))
    print(
        f'corriente circulante: {i_30:.3f} pu con 30°; 1 pu con {theta_nominal:.2f}° '
        f'(diferencia de tensión con 30°: {2 * math.sin(math.radians(15)):.4f} pu)'
    )

    fig, ax = plt.subplots(figsize=(11, 5.8))
    ax.plot(desfase, corriente, color=AZUL, lw=2.8)
    ax.axhline(1, color=AGUA, lw=2, ls='--')
    ax.text(34.5, 0.9, 'corriente nominal (a trazos)', color=AGUA, fontsize=18, ha='right', va='top')
    ax.plot([theta_nominal], [1], 'o', color=AGUA, ms=9)
    ax.text(theta_nominal + 0.8, 0.9, f'{theta_nominal:.1f}°', color=AGUA, fontsize=18, va='top')
    ax.plot([30], [i_30], 'o', color=NARANJA, ms=9)
    ax.text(29.5, i_30 + 0.12, f'Yd1 ∥ Yy0: {i_30:.2f} pu', color=NARANJA, fontsize=18, ha='right', va='bottom')
    ax.set_xlim(0, 35)
    ax.set_ylim(0, 3.4)
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30, 35])
    ax.set_xlabel('diferencia de desfase entre los dos bancos (°)')
    ax.set_ylabel('corriente circulante (pu)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-corriente-circulante.png')


NODO = {'color': AZUL, 'fontsize': 22}
# Radio de los puntos de polaridad de los devanados, más chicos que los de un nodo.
RADIO_PUNTO = 0.11
# Escala del símbolo de transformador de schemdraw (1.6 unidades de alto sin escalar).
ESCALA_TRAFO = 1.5


def tension(x: float, y_mas: float, y_menos: float, nombre: str, lado: str = 'right', dx: float = 0.45) -> None:
    """Una tensión rotulada con su + arriba (y_mas), su − abajo (y_menos) y su nombre al medio, en azul."""
    signo = 1 if lado == 'right' else -1
    xt = x + signo * dx
    elm.Label().at((xt, y_mas)).label('+', color=AZUL, fontsize=22)
    elm.Label().at((xt, y_menos)).label('−', color=AZUL, fontsize=22)
    ha = 'left' if lado == 'right' else 'right'
    elm.Label().at((xt - signo * 0.2, (y_mas + y_menos) / 2)).label(nombre, color=AZUL, fontsize=22, halign=ha)


def transformador(
    x: float, y_abajo: float, alto: float, punto_primario: str = 'arriba', punto_secundario: str = 'arriba'
) -> elm.Element:
    """Un transformador con núcleo entre las líneas y = y_abajo y y = y_abajo + alto, con el primario en x.

    Los terminales del símbolo se unen con conductores verticales a las dos líneas; los puntos de polaridad, chicos,
    van del lado de afuera de cada devanado. Devuelve el elemento, con los anclajes p1, p2 (primario) y s1, s2.
    """
    alto_trafo = 1.6 * ESCALA_TRAFO
    y0 = y_abajo + (alto - alto_trafo) / 2
    t = elm.Transformer(t1=4, t2=4, core=True).scale(ESCALA_TRAFO).at((x, y0)).anchor('p2')
    for terminal in (t.p1, t.s1):
        elm.Line().up().at(terminal).toy(y_abajo + alto)
    for terminal in (t.p2, t.s2):
        elm.Line().down().at(terminal).toy(y_abajo)
    margen = 0.32
    y_p = t.p1[1] - 0.25 if punto_primario == 'arriba' else t.p2[1] + 0.25
    y_s = t.s1[1] - 0.25 if punto_secundario == 'arriba' else t.s2[1] + 0.25
    elm.Dot(radius=RADIO_PUNTO).at((t.p1[0] - margen, y_p))
    elm.Dot(radius=RADIO_PUNTO).at((t.s1[0] + margen, y_s))
    return t


def esquema_alimentador(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 13.5: por fase, barra de 132 kV, transformador ideal 1:n, alimentador y carga."""
    alto = 4.5
    xt = 5.0
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length((alto - 3) / 2)
        elm.SourceV().up().label('$\\mathbf{V}_1 =$\n76.21∠0° kV', loc='top', ofst=0.25)
        elm.Line().up().toy(alto)
        nodo((0, alto), 'barra de 132 kV', loc='top', ofst=(0, 0.1), fontsize=NODO['fontsize'])
        elm.Line().right().tox(xt)
        corriente(d, (1.6, alto), 'right', '$\\mathbf{I}_1$', loc='bot')
        t = transformador(xt, 0, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('$1 : n$', fontsize=20)
        secundario(xt + 0.5, -0.6, 'ideal, $n = 0.1$')
        elm.Line().right().at((t.s1[0], alto)).length(1.4)
        corriente(d, (t.s1[0] + 0.3, alto), 'right', '$\\mathbf{I}_2$', loc='bot')
        elm.ResistorIEC().right().label('$\\mathbf{Z}_a = 0.4 + j0.8$ Ω', loc='top')
        xc = t.s1[0] + 1.4 + 3 + 1.2
        elm.Line().right().tox(xc)
        secundario(t.s1[0] + 1.4 + 1.5, alto - 0.75, 'alimentador')
        elm.Line().down().at((xc, alto)).length((alto - 3) / 2)
        carga = elm.ResistorIEC().down().label('$\\mathbf{Z}_c =$\n$10.454 + j5.063$ Ω', loc='bot', ofst=0.35)
        elm.Line().down().toy(0)
        tension(xc, carga.start[1] - 0.2, carga.end[1] + 0.2, '$\\mathbf{V}_c$', lado='left', dx=0.75)
        secundario(xc + 1.0, carga.center[1] - 1.1, 'carga')
        elm.Line().left().tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -1.2, 'por fase; datos supuestos')
    guardar_esquema(d, destinos, 'esquema-alimentador-132kv')


def esquema_por_unidad(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 13.5: el mismo circuito en por unidad, con z_T y sin transformador ideal."""
    alto = 4.5
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length((alto - 3) / 2)
        elm.SourceV().up().label('$v = 1\\angle 0°$', loc='top', ofst=0.25)
        elm.Line().up().toy(alto)
        nodo((0, alto), 'barra de\n132 kV', loc='left', ofst=(-0.1, 0.3), fontsize=NODO['fontsize'])
        elm.Line().right().length(2.2)
        corriente(d, (0.4, alto), 'right', '$i$', loc='bot')
        trafo = elm.ResistorIEC().right().label('$z_T =$\n$0.0045 + j0.0999$', loc='top')
        secundario(trafo.center[0], alto - 0.75, 'transformador')
        elm.Line().right().length(2.2)
        bornes = (trafo.end[0] + 2.2, alto)
        nodo(bornes, 'bornes de\n13.2 kV', loc='bot', ofst=(0, -0.15), fontsize=NODO['fontsize'])
        elm.Line().right().length(2.2)
        alimentador = elm.ResistorIEC().right().label('$z_a =$\n$0.0918 + j0.1837$', loc='top')
        secundario(alimentador.center[0], alto - 0.75, 'alimentador')
        elm.Line().right().length(1.5)
        xc = alimentador.end[0] + 1.5
        elm.Line().down().length((alto - 3) / 2)
        carga = elm.ResistorIEC().down().label('$z_c =$\n$2.400 + j1.162$', loc='bot', ofst=0.35)
        elm.Line().down().toy(0)
        tension(xc, carga.start[1] - 0.2, carga.end[1] + 0.2, '$v_c$', lado='left', dx=0.75)
        secundario(xc + 1.0, carga.center[1] - 1.1, 'carga')
        elm.Line().left().tox(0)
        secundario(bornes[0], -0.6, 'por unidad: $S_b = 40$ MVA, bases de 132 y 13.2 kV; datos supuestos')
    guardar_esquema(d, destinos, 'esquema-alimentador-por-unidad')


def esquema_autotransformador(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 13.6: una fase del banco de autotransformadores de 132/66 kV y 150 MVA."""
    with dibujo() as d:
        auto = elm.Transformer(t1=8, t2=0, core=True).reverse().scale(ESCALA_TRAFO).at((6, 0)).anchor('p2')
        x, y_h, y_x = auto.p1[0], auto.p1[1], auto.tapP4[1]
        # Lado de 132 kV: el terminal H, arriba, llega desde la izquierda.
        elm.Line().up().at(auto.p1).length(1.2)
        elm.Line().left().length(5)
        elm.Dot(open=True)
        nodo((x, y_h + 1.2), 'H', loc='top', ofst=(0, 0.05), fontsize=NODO['fontsize'])
        secundario(x - 5, y_h + 1.95, 'red de 132 kV')
        corriente(d, (x - 4.0, y_h + 1.2), 'right', '$I_H = 656.1$ A', loc='bot')
        # Lado de 66 kV: la toma X sale hacia la derecha.
        elm.Line().right().at(auto.tapP4).length(6)
        elm.Dot(open=True)
        nodo(auto.tapP4, 'X', loc='top', ofst=(0.35, 0.05), fontsize=NODO['fontsize'])
        secundario(x + 6, y_x + 0.75, 'red de 66 kV')
        corriente(d, (x + 4.2, y_x), 'right', '$I_L = 1312.2$ A', loc='bot')
        # Neutro a tierra; la corriente del devanado común sube hacia la toma.
        elm.Line().down().at(auto.p2).length(1.2)
        elm.Ground()
        corriente(d, (x, -1.1), 'up', '$I_L - I_H = 656.1$ A', loc='bot')
        # Puntos de polaridad en el extremo superior de cada parte del devanado.
        elm.Dot(radius=RADIO_PUNTO).at((x + 0.32, y_h - 0.25))
        elm.Dot(radius=RADIO_PUNTO).at((x + 0.32, y_x - 0.25))
        tension(x + 0.4, y_h - 0.3, y_x + 0.4, '38.11 kV', dx=1.0)
        tension(x + 0.4, y_x - 0.7, auto.p2[1] + 0.3, '38.11 kV', dx=1.0)
        secundario(x - 3.3, (y_h + y_x) / 2, 'devanado serie')
        secundario(x - 3.3, (y_x + auto.p2[1]) / 2, 'devanado común')
        secundario(x, -2.4, 'una fase del banco en estrella; ideal; datos supuestos')
    guardar_esquema(d, destinos, 'esquema-autotransformador-132-66kv')


def unidad(x: float, y0: float, punto_secundario: str = 'arriba') -> elm.Element:
    """Una unidad monofásica del banco: transformador con núcleo, primario en x, terminal p2 a la altura y0."""
    t = elm.Transformer(t1=4, t2=4, core=True).scale(ESCALA_TRAFO).at((x, y0)).anchor('p2')
    elm.Dot(radius=RADIO_PUNTO).at((t.p1[0] - 0.32, t.p1[1] - 0.25))
    y_s = t.s1[1] - 0.25 if punto_secundario == 'arriba' else t.s2[1] + 0.25
    elm.Dot(radius=RADIO_PUNTO).at((t.s1[0] + 0.32, y_s))
    return t


def esquema_banco_yd(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 13.7: banco Yd1 de tres monofásicos, primarios en Y y secundarios en Δ."""
    paso = 3.2
    xt, x_neutro, x_term = 4.5, 0.5, 2.5
    with dibujo() as d:
        # Margen extra: la nota de la carga, abajo a la derecha, es lo que fija el borde derecho del dibujo.
        d.config(margin=0.5)
        unidades = [unidad(xt, 2 * paso - k * paso) for k in range(3)]
        # Primarios en estrella: cada uno entre su fase y el neutro común, a tierra.
        for fase, t in zip('ABC', unidades, strict=True):
            elm.Line().left().at(t.p1).tox(x_term)
            elm.Dot(open=True).label(fase, loc='top', **NODO)
            elm.Line().left().at(t.p2).tox(x_neutro)
        elm.Line().down().at((x_neutro, unidades[0].p2[1])).toy(unidades[2].p2[1])
        for t in unidades[:2]:
            elm.Dot().at((x_neutro, t.p2[1]))
        elm.Line().down().at((x_neutro, unidades[2].p2[1])).length(0.6)
        elm.Ground()
        nodo((x_neutro, unidades[2].p2[1]), 'N', loc='left', ofst=(-0.1, 0.2), fontsize=NODO['fontsize'])
        corriente(d, (x_term + 0.3, unidades[0].p1[1]), 'right', '$\\mathbf{I}_A$', loc='bot', largo=0.7)
        # Secundarios en delta: A entre a y b, B entre b y c, C entre c y a (el punto en el primer terminal).
        xs = unidades[0].s1[0]
        x_salida, x_retorno = xs + 3.5, xs + 5.0
        for t_arriba, t_abajo in zip(unidades[:2], unidades[1:], strict=True):
            elm.Line().down().at(t_arriba.s2).to(t_abajo.s1)
        y_tope = unidades[0].s1[1] + 0.7
        y_piso = unidades[2].s2[1] - 0.7
        elm.Line().down().at(unidades[2].s2).toy(y_piso)
        elm.Line().right().tox(x_retorno)
        elm.Line().up().toy(y_tope)
        elm.Line().left().tox(xs)
        elm.Line().down().toy(unidades[0].s1[1])
        nodos = {
            'a': unidades[0].s1,
            'b': (xs, (unidades[0].s2[1] + unidades[1].s1[1]) / 2),
            'c': (xs, (unidades[1].s2[1] + unidades[2].s1[1]) / 2),
        }
        for nombre, punto in nodos.items():
            elm.Dot(color=AZUL).at(punto)
            elm.Line().right().at(punto).tox(x_salida)
            elm.Dot(open=True).label(nombre, loc='right', **NODO)
        corriente(d, (xs + 1.2, nodos['a'][1]), 'right', '$\\mathbf{I}_a$', loc='bot', largo=0.7)
        elm.Label().at((xt + 0.75, y_tope + 0.15)).label('$1 : n$', fontsize=22)
        # El esquema es casi cuadrado: aun en su propia diapositiva se ve a menos de la mitad de su tamaño, así que
        # sus textos secundarios van a 20 pt para leerse con unos 18 px en el portátil.
        secundario(x_term - 0.6, y_tope + 0.9, '132 kV, $\\mathbf{V}_{AN} = 76.21\\angle 0°$ kV', fontsize=20)
        secundario(x_salida - 2.8, y_piso - 0.6, '13.2 kV, a la carga de 30 MW', fontsize=20)
        secundario(xt + 0.75, y_piso - 1.35, '$n = \\sqrt{3}/10$; ideales; datos supuestos', fontsize=20)
    guardar_esquema(d, destinos, 'esquema-banco-yd1')


def esquema_bancos_paralelo(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de la sección 13.7: Yd1 y Yy0 en paralelo, por fase y en por unidad, en vacío."""
    y_1, y_2 = 6.0, 1.6
    x_bus, x_t, x_der = 1.5, 7.5, 11.5
    with dibujo() as d:
        elm.Line().up().at((0, y_2 - 0.5)).length(0.5)
        elm.SourceV().up().label('$v = 1\\angle 0°$', loc='top', ofst=0.25)
        elm.Line().up().toy(y_1)
        elm.Line().right().tox(x_bus)
        elm.Ground().at((0, y_2 - 0.5))
        elm.Line().down().at((x_bus, y_1)).toy(y_2)
        nodo((x_bus, y_1), 'barra de\n132 kV', loc='top', ofst=(0, 0.1), fontsize=NODO['fontsize'])
        elm.Dot().at((x_bus, y_2))
        elm.Line().up().at((x_der, y_2)).toy(y_1)
        nodo((x_der, y_1), 'barra de\n13.2 kV', loc='right', ofst=(0.1, 0.35), fontsize=NODO['fontsize'])
        elm.Dot().at((x_der, y_2))
        secundario(x_der + 1.35, y_1 - 0.95, '(en vacío)')
        ramas = ((y_1, 'Yd1: $1 : 1\\angle{-30°}$', 'right'), (y_2, 'Yy0: $1 : 1$', 'left'))
        for y, rotulo, sentido in ramas:
            elm.Line().right().at((x_bus, y)).length(1.6)
            elm.ResistorIEC().right().label('$z = j0.1$', loc='top')
            elm.Line().right().tox(x_t)
            t = elm.Transformer(t1=4, t2=4, core=True).scale(ESCALA_TRAFO).at((x_t, y)).anchor('p1')
            elm.Dot(radius=RADIO_PUNTO).at((t.p1[0] - 0.32, t.p1[1] - 0.25))
            elm.Dot(radius=RADIO_PUNTO).at((t.s1[0] + 0.32, t.s1[1] - 0.25))
            elm.Ground().at(t.p2)
            elm.Ground().at(t.s2)
            elm.Line().right().at(t.s1).tox(x_der)
            elm.Label().at(((t.p1[0] + t.s1[0]) / 2, y + 0.55)).label(rotulo, fontsize=20)
            inicio = x_bus + 0.2 if sentido == 'right' else x_bus + 1.0
            corriente(d, (inicio, y), sentido, '$i_{\\mathrm{circ}}$', loc='bot')
        secundario((x_bus + x_der) / 2, y_2 - 3.6, 'por unidad; $u_k = 10$ % por banco (datos supuestos)')
    guardar_esquema(d, destinos, 'esquema-bancos-paralelo')


def esquemas(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_alimentador(destinos)
        esquema_por_unidad(destinos)
        esquema_autotransformador(destinos)
        esquema_banco_yd(destinos)
        esquema_bancos_paralelo(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    energia(destinos)
    ahorro_autotransformador(destinos)
    desfase_yd(destinos)
    corriente_circulante(destinos)
    esquemas(destinos)


if __name__ == '__main__':
    main()
