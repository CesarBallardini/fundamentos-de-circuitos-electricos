"""Gráficas y esquemas del capítulo 17 a partir de los valores de los apuntes.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap17 slides/img/cap17 docs/apuntes/img/cap17
"""

import math
import pathlib
import shutil
import sys
from typing import TYPE_CHECKING, Any

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from coursetools.figures import esquemas
from coursetools.figures.esquemas import NOTA, elm, nodo, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable, Iterable

    from matplotlib.axes import Axes
    from matplotlib.figure import Figure

AZUL = '#257de0'
NARANJA = '#f47230'
AGUA = '#00b894'
VIOLETA = '#8e44ad'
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

# Red de 50 Hz de los ejemplos originales.
W_RED = 2 * math.pi * 50
T_RED = 0.02

# Rectificador de seis pulsos ideal (dato supuesto): corriente continua de 100 A.
I_D = 100.0

# Corriente con armónicos del capítulo 11 (A eficaces, grados): fundamental, 3.a, 5.a y 7.a.
I_CAP11 = {1: (100.0, -20.0), 3: (30.0, 40.0), 5: (20.0, -70.0), 7: (10.0, 15.0)}


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en la primera carpeta de salida, la copia en las demás y la cierra."""
    # Se dibuja una sola vez: con layout='constrained' cada dibujo reajusta la disposición en fracciones de píxel
    # y dos guardados seguidos podrían no salir idénticos.
    primero = destinos[0] / nombre
    fig.savefig(primero, dpi=150)
    for carpeta in destinos[1:]:
        shutil.copyfile(primero, carpeta / nombre)
    plt.close(fig)


def raiz(funcion: Callable[[float], float], a: float, b: float, pasos: int = 200) -> float:
    """Busca por bisección una raíz de la función en [a, b] (los signos en los extremos deben ser opuestos)."""
    fa = funcion(a)
    for _ in range(pasos):
        m = (a + b) / 2
        fm = funcion(m)
        if (fm < 0) == (fa < 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def anotar(ax: Axes, texto: str, xy: tuple[float, float], xytext: tuple[float, float], **kw: Any) -> None:
    """Rótulo con una línea fina hasta el punto."""
    ax.annotate(
        texto,
        xy=xy,
        xytext=xytext,
        fontsize=kw.pop('fontsize', 17),
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
        **kw,
    )


def gibbs(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 17.1 del libro: sumas parciales de la onda cuadrada de 0 a 1 con T = 2 s y el fenómeno de Gibbs."""

    def suma(t: float | np.ndarray, n_max: int) -> float | np.ndarray:
        return 0.5 + sum(2 / (n * math.pi) * np.sin(n * math.pi * t) for n in range(1, n_max + 1, 2))

    def derivada(t: float, n_max: int) -> float:
        return sum(2 * math.cos(n * math.pi * t) for n in range(1, n_max + 1, 2))

    picos = {}
    for n_max in (11, 51):
        t_p = raiz(lambda t, n=n_max: derivada(t, n), 0.5 / (n_max + 1), 1.5 / (n_max + 1))
        picos[n_max] = (t_p, float(suma(t_p, n_max)))
    print(
        'gibbs: '
        + '; '.join(f'N = {n}: primer pico {v:.6f} en t = {t:.6f} s' for n, (t, v) in picos.items())
        + f'; límite {0.5 + 0.5 * 1.1789797444721672:.6f}'
    )

    t = np.linspace(-0.5, 2.5, 6001)
    cuadrada = np.where((t % 2) < 1, 1.0, 0.0)
    fig, ax = plt.subplots(figsize=(10.2, 5.5), layout='constrained')
    ax.plot(t, cuadrada, color=TEXTO_2, lw=2.0, ls='--', label='f(t)')
    for n_max, color, ancho in ((1, AGUA, 2.2), (5, NARANJA, 2.2), (11, AZUL, 2.6)):
        ax.plot(t, suma(t, n_max), color=color, lw=ancho, label=f'hasta n = {n_max}')
    t_11, v_11 = picos[11]
    ax.plot([t_11], [v_11], 'o', color=AZUL, ms=8)
    anotar(ax, f'{v_11:.4f} en t = {t_11:.4f} s', (t_11, v_11), (0.18, 1.25))
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(-0.2, 1.35)
    ax.set_xlabel('t (s)')
    ax.set_ylabel('f(t) y sumas parciales')
    # La leyenda va sobre los ejes: abajo, dentro, tocaba las curvas cerca de -0.15.
    ax.legend(loc='lower center', fontsize=16, ncol=4, bbox_to_anchor=(0.5, 1.0))
    guardar(fig, destinos, 'grafica-gibbs.png')


def coef_rectificador(n: int) -> float:
    """Coeficiente an de la corriente de línea del puente de seis pulsos, con el origen en el centro del bloque."""
    return 4 * I_D / (n * math.pi) * math.sin(n * math.pi / 2) * math.cos(n * math.pi / 6)


def rectificador(destinos: list[pathlib.Path]) -> None:
    """Corriente de línea de un rectificador de seis pulsos ideal: forma de onda, suma parcial y espectro."""
    ordenes = [n for n in range(1, 50) if abs(coef_rectificador(n)) > 1e-9]
    i1 = abs(coef_rectificador(1)) / math.sqrt(2)
    i_rms = math.sqrt(2 / 3) * I_D

    def parcial(t: float | np.ndarray, n_max: int = 13) -> float | np.ndarray:
        return sum(coef_rectificador(n) * np.cos(n * W_RED * t) for n in ordenes if n <= n_max)

    def derivada(t: float, n_max: int = 13) -> float:
        return sum(-coef_rectificador(n) * n * W_RED * math.sin(n * W_RED * t) for n in ordenes if n <= n_max)

    t_p = raiz(derivada, 2.3e-3, 3.0e-3)
    v_p = float(parcial(t_p))
    thd = math.sqrt(i_rms**2 - i1**2) / i1
    print(
        f'rectificador: órdenes {ordenes[:8]}...; I1 = {i1:.3f} A ef., Irms = {i_rms:.3f} A, THD = {100 * thd:.2f} %; '
        f'suma hasta 13: pico {v_p:.3f} A en t = {1e3 * t_p:.4f} ms, en t = 0: {float(parcial(0.0)):.3f} A'
    )

    t = np.linspace(-T_RED / 2, T_RED / 2, 8001)
    th = W_RED * t
    ideal = np.where(np.abs(th) < math.pi / 3, I_D, np.where(np.abs(th) > 2 * math.pi / 3, -I_D, 0.0))
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.2, 4.4), gridspec_kw={'width_ratios': [1.6, 1]}, layout='constrained'
    )
    ax1.plot(1e3 * t, ideal, color=TEXTO_2, lw=2.0, ls='--', label='ideal')
    ax1.plot(1e3 * t, parcial(t), color=AZUL, lw=2.6, label='hasta n = 13')
    ax1.plot([1e3 * t_p], [v_p], 'o', color=AZUL, ms=8)
    anotar(ax1, f'{v_p:.2f} A en {1e3 * t_p:.3f} ms', (1e3 * t_p, v_p), (-9.5, 120))
    ax1.set_xlim(-10, 10)
    ax1.set_ylim(-140, 145)
    ax1.set_xticks([-10, -6.667, -3.333, 0, 3.333, 6.667, 10])
    ax1.set_xticklabels(['−10', '−6.67', '−3.33', '0', '3.33', '6.67', '10'], fontsize=14)
    ax1.set_xlabel('t (ms)')
    ax1.set_ylabel('$i_a$ (A)')
    ax1.legend(loc='lower center', fontsize=16)

    visibles = [n for n in ordenes if n <= 25]
    relativo = [100 * abs(coef_rectificador(n) / coef_rectificador(1)) for n in visibles]
    ax2.bar(visibles, relativo, width=0.9, color=AZUL)
    # 20.0 sobre su barra y 14.3 a la derecha de la suya, para que no se toquen.
    ax2.text(visibles[1], relativo[1] + 2, f'{relativo[1]:.1f}', ha='center', fontsize=14, color=TEXTO)
    ax2.text(visibles[2] + 0.7, relativo[2], f'{relativo[2]:.1f}', ha='left', va='center', fontsize=14, color=TEXTO)
    ax2.set_xlim(0, 26)
    ax2.set_ylim(0, 110)
    # Los órdenes van de a pares (6k ± 1), a 2 de distancia: el segundo de cada par va en una segunda fila.
    ax2.set_xticks(visibles)
    ax2.set_xticklabels([str(n) if n % 6 != 1 or n == 1 else f'\n{n}' for n in visibles], fontsize=14)
    ax2.set_xlabel('orden armónico n')
    ax2.set_ylabel('$I_n/I_1$ (%)')
    ax2.set_title(f'THD = {100 * thd:.2f} %\n(todas las armónicas)', fontsize=17)
    guardar(fig, destinos, 'grafica-rectificador.png')


def neutro(destinos: list[pathlib.Path]) -> None:
    """Corrientes de fase con armónicos (datos del capítulo 11) en una carga trifásica equilibrada y la del neutro."""

    def i_fase(t: np.ndarray) -> float | np.ndarray:
        return sum(math.sqrt(2) * i * np.cos(n * W_RED * t + math.radians(ph)) for n, (i, ph) in I_CAP11.items())

    t = np.linspace(0, T_RED, 40001)
    ia, ib, ic = i_fase(t), i_fase(t - T_RED / 3), i_fase(t + T_RED / 3)
    i_n = ia + ib + ic
    # El neutro sólo lleva la tercera armónica: 3 * 30 * sqrt(2) de pico, exacto.
    pico_n = 3 * I_CAP11[3][0] * math.sqrt(2)
    t_n = (-math.radians(I_CAP11[3][1]) / (3 * W_RED)) % (T_RED / 3)
    rms_fase = math.sqrt(sum(i**2 for i, _ in I_CAP11.values()))
    print(
        f'neutro: Irms fase = {rms_fase:.2f} A, Irms neutro = {3 * I_CAP11[3][0]:.2f} A, '
        f'pico del neutro {pico_n:.3f} A en t = {1e3 * t_n:.4f} ms (comprobación {np.max(i_n):.3f} A)'
    )
    fig, ax = plt.subplots(figsize=(10.2, 5.5))
    for curva, nombre, color in ((ia, '$i_a$', AZUL), (ib, '$i_b$', NARANJA), (ic, '$i_c$', AGUA)):
        ax.plot(1e3 * t, curva, color=color, lw=1.8, label=nombre)
    ax.plot(1e3 * t, i_n, color=TEXTO, lw=3.0, label='$i_n = i_a + i_b + i_c$')
    ax.plot([1e3 * t_n], [pico_n], 'o', color=TEXTO, ms=8)
    anotar(ax, f'{pico_n:.2f} A, a 150 Hz', (1e3 * t_n, pico_n), (5.5, 232))
    ax.set_xlim(0, 20)
    ax.set_ylim(-260, 260)
    ax.set_xlabel('t (ms)')
    ax.set_ylabel('corriente (A)')
    ax.legend(loc='lower center', fontsize=16, ncol=4, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-neutro.png')


def casquete(theta: np.ndarray, alfa: float) -> np.ndarray:
    """Pulsos de coseno recortado de semiancho alfa, de pico 1, centrados en theta = 0 (mod 2 pi)."""
    th = (theta + math.pi) % (2 * math.pi) - math.pi
    return np.where(np.abs(th) < alfa, (np.cos(th) - math.cos(alfa)) / (1 - math.cos(alfa)), 0.0)


def conexion(destinos: list[pathlib.Path]) -> None:
    """Corriente de conexión (pulsos de un solo signo) frente a la de magnetización simétrica: espectros."""
    alfa = math.radians(60)
    puntos = 1 << 14
    th = 2 * math.pi * np.arange(puntos) / puntos
    unipolar = casquete(th, alfa)
    simetrica = casquete(th, alfa) - casquete(th - math.pi, alfa)
    espectros = {}
    for nombre, x in (('unipolar', unipolar), ('simetrica', simetrica)):
        c = np.fft.fft(x) / puntos
        espectros[nombre] = [abs(c[0]) / (2 * abs(c[1])) * 100] + [100 * abs(c[n]) / abs(c[1]) for n in range(1, 8)]
    print(
        'conexión (alfa = 60°): unipolar '
        + ', '.join(f'{v:.2f}' for v in espectros['unipolar'])
        + ' %; simétrica '
        + ', '.join(f'{v:.2f}' for v in espectros['simetrica'])
        + ' % (cd/A1, A1..A7 relativos a A1)'
    )

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.2, 4.4), gridspec_kw={'width_ratios': [1.1, 1]}, layout='constrained'
    )
    t = np.linspace(0, 2 * T_RED, 4001)
    ax1.plot(1e3 * t, casquete(W_RED * t, alfa), color=NARANJA, lw=2.6, label='conexión (un signo)')
    ax1.plot(
        1e3 * t,
        casquete(W_RED * t, alfa) - casquete(W_RED * t - math.pi, alfa),
        color=AZUL,
        lw=2.0,
        ls='--',
        label='magnetización (simétrica)',
    )
    ax1.set_xlim(0, 40)
    ax1.set_ylim(-1.2, 1.2)
    ax1.set_xlabel('t (ms)')
    ax1.set_ylabel('$i/I_p$')
    # Las leyendas van sobre los ejes: dentro tapaban las curvas y las barras.
    ax1.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=15)

    ordenes = np.arange(0, 8)
    ax2.bar(ordenes - 0.2, espectros['unipolar'], width=0.4, color=NARANJA, label='conexión')
    ax2.bar(ordenes + 0.2, espectros['simetrica'], width=0.4, color=AZUL, label='magnetización')
    for n in (0, 2, 3):
        v = espectros['unipolar'][n]
        ax2.text(n, v + 2, f'{v:.1f}', ha='center', fontsize=14, color=TEXTO)
    ax2.set_xticks(ordenes)
    ax2.set_xticklabels(['cd', '1', '2', '3', '4', '5', '6', '7'])
    ax2.set_ylim(0, 112)
    ax2.set_xlabel('orden armónico n')
    ax2.set_ylabel('respecto de la\nfundamental (%)')
    ax2.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=15)
    guardar(fig, destinos, 'grafica-conexion.png')


def senc(destinos: list[pathlib.Path]) -> None:
    """Espectro de amplitud del tren de pulsos del libro (A = 10, tau = 2, T = 10): |cn| = 2 |senc(n pi / 5)|."""
    n = np.arange(-15, 16)
    cn = 2 * np.abs(np.sinc(n / 5))  # np.sinc(x) = sen(pi x) / (pi x)
    x = np.linspace(-15.5, 15.5, 3001)
    print('senc: |cn| para n = 0 a 10: ' + ', '.join(f'{v:.3f}' for v in cn[15:26]))

    fig, ax = plt.subplots(figsize=(8.3, 4.5), layout='constrained')
    ax.plot(
        x,
        2 * np.abs(np.sinc(x / 5)),
        color=TEXTO_2,
        lw=1.8,
        ls='--',
        label='envolvente $2\\,|\\mathrm{senc}(n\\pi/5)|$',
    )
    ax.vlines(n, 0, cn, color=AZUL, lw=4)
    ax.plot(n, cn, 'o', color=AZUL, ms=7, label='$|c_n|$')
    ax.text(0, cn[15] + 0.08, f'{cn[15]:.2f}', ha='center', fontsize=14, color=TEXTO)
    for k in (1, 2, 3, 4, 7, 9):
        ax.text(k + 0.2, cn[k + 15] + 0.04, f'{cn[k + 15]:.2f}', ha='left', fontsize=14, color=TEXTO)
    # La etiqueta de n = 6 va arriba, con una línea: junto a su punto tocaría las de n = 4 y n = 7.
    anotar(ax, f'{cn[21]:.2f}', (6, cn[21]), (6.4, 0.8), fontsize=14, ha='center')
    for k in (-10, -5, 5, 10, 15):
        ax.text(k, -0.2, 'cero', ha='center', fontsize=13, color=NARANJA)
    ax.set_xlim(-15.8, 15.8)
    ax.set_ylim(-0.3, 2.3)
    ax.set_xticks(range(-15, 16, 5))
    ax.set_xlabel('orden n (frecuencia $n\\omega_0$, $\\omega_0 = 0.2\\pi$ rad/s)')
    ax.set_ylabel('$|c_n|$')
    # La leyenda va sobre los ejes: dentro tapaba las etiquetas de n = 0 y n = 1.
    ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=16, ncol=2)
    guardar(fig, destinos, 'grafica-senc.png')


def aliasing(destinos: list[pathlib.Path]) -> None:
    """DFT de la corriente ideal del rectificador con 27 muestras por período frente a los coeficientes exactos."""
    muestras = 27

    def onda(theta: np.ndarray) -> np.ndarray:
        th = (theta + math.pi) % (2 * math.pi) - math.pi
        return np.where(np.abs(th) < math.pi / 3, I_D, np.where(np.abs(th) > 2 * math.pi / 3, -I_D, 0.0))

    # Primera muestra medio intervalo después del centro del bloque positivo; ninguna cae en un salto.
    theta = 2 * math.pi * (np.arange(muestras) + 0.5) / muestras
    c = np.fft.fft(onda(theta)) / muestras
    ordenes = np.arange(0, 14)
    dft = np.array([abs(c[0])] + [2 * abs(c[k]) for k in range(1, 14)])
    exacto = np.array([0.0] + [abs(coef_rectificador(k)) for k in range(1, 14)])
    print(
        'aliasing (27 muestras): '
        + ', '.join(f'n = {k}: {d:.2f} (exacto {e:.2f})' for k, d, e in zip(ordenes, dft, exacto, strict=True))
        + ' A de pico'
    )
    # Con la primera muestra en el centro del bloque el aliasing da otros valores: el resultado depende de la fase.
    c_centro = np.fft.fft(onda(2 * math.pi * np.arange(muestras) / muestras)) / muestras
    print(
        f'aliasing con la primera muestra en el centro: A5 = {2 * abs(c_centro[5]):.2f}, '
        f'A13 = {2 * abs(c_centro[13]):.2f}, cd = {abs(c_centro[0]):.2f} A'
    )

    visibles = [k for k in ordenes if k != 1]
    fig, ax = plt.subplots(figsize=(8.3, 4.5), layout='constrained')
    ax.bar(np.array(visibles) - 0.2, exacto[visibles], width=0.4, color=TEXTO_2, label='exacto')
    ax.bar(np.array(visibles) + 0.2, dft[visibles], width=0.4, color=NARANJA, label='DFT con 27 muestras')
    for k in (5, 7, 13):
        ax.text(k - 0.02, exacto[k] + 0.5, f'{exacto[k]:.1f}', ha='right', fontsize=13, color=TEXTO_2)
        ax.text(k + 0.02, dft[k] + 0.5, f'{dft[k]:.1f}', ha='left', fontsize=13, color=NARANJA)
    ax.set_xticks(visibles)
    ax.set_xticklabels(['cd'] + [str(k) for k in visibles[1:]])
    ax.set_ylim(0, 26)
    ax.set_xlabel('orden armónico n')
    ax.set_ylabel('$A_n$ (A de pico)')
    # Título y leyenda en la figura, sobre los ejes: el título es más ancho que los ejes y la leyenda taparía barras.
    fig.suptitle(
        f'fundamental: {exacto[1]:.1f} A exacta, {dft[1]:.1f} A con 27 muestras\n'
        'primera muestra medio intervalo después del centro del bloque positivo',
        fontsize=15,
    )
    ax.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=16, ncol=2)
    guardar(fig, destinos, 'grafica-aliasing.png')


def conductor_con_saltos(x_0: float, x_1: float, y: float, cruces: Iterable[float], medio: float = 0.3) -> None:
    """Un conductor horizontal de x_0 a x_1 que salta, sin conectarse, los conductores verticales de cruces."""
    x = x_0
    for x_c in cruces:
        elm.Line().at((x, y)).to((x_c - medio, y))
        elm.Arc2(k=1.1).at((x_c - medio, y)).to((x_c + medio, y))
        x = x_c + medio
    elm.Line().at((x, y)).to((x_1, y))


def esquema_rectificador(destinos: list[pathlib.Path]) -> None:
    """Ejemplo A (sección 17.3): puente trifásico de seis diodos con una carga de cd de corriente constante."""
    with esquemas.dibujo() as d:
        y_p, y_n = 4.0, -4.0
        ramas = {'a': (5.0, 1.0), 'b': (8.5, 0.0), 'c': (12.0, -1.0)}
        x_r = 17.5
        for fase, (x, y_m) in ramas.items():
            # Diodo superior: cátodo a la barra positiva; inferior: ánodo a la negativa.
            elm.Diode().up().at((x, 2.0)).to((x, y_p))
            elm.Diode().up().at((x, y_n)).to((x, -2.0))
            elm.Line().at((x, -2.0)).to((x, 2.0))
            elm.Dot().at((x, y_m))
            cruces = [xr for xr, _ in ramas.values() if xr < x]
            conductor_con_saltos(0.0, x, y_m, cruces)
            nodo((0.0, y_m), f'${fase}$', loc='left', ofst=None, fontsize=22, abierto=True)
        esquemas.corriente(d, (1.2, 1.0), 'right', '$i_a$')
        elm.Line().at((5.0, y_p)).to((x_r, y_p))
        elm.Line().at((5.0, y_n)).to((x_r, y_n))
        esquemas.corriente(d, (12.8, y_p), 'right', '$I_d$')
        elm.Inductor().down().at((x_r, y_p)).to((x_r, 0.5)).label('$L_d$', loc='bot')
        elm.Resistor().down().at((x_r, 0.5)).to((x_r, -2.5)).label('carga', loc='top', **NOTA)
        elm.Line().at((x_r, -2.5)).to((x_r, y_n))
        elm.Gap().down().at((14.8, y_p - 0.6)).to((14.8, y_n + 0.6)).label(('+', '$V_d$', '−'), color=AZUL)
        secundario(1.6, 3.2, 'red de 380 V')
        secundario(1.6, 2.4, '50 Hz')
        secundario(8.5, y_n - 1.0, 'datos supuestos: $I_d$ = 100 A constante ($L_d$ muy grande)')
    esquemas.guardar(d, destinos, 'esquema-rectificador')


def esquema_neutro(destinos: list[pathlib.Path]) -> None:
    """Ejemplo B (sección 17.4): fuente en estrella de cuatro hilos y tres cargas electrónicas iguales."""
    filas = {'a': 5.2, 'b': 2.6, 'c': 0.0}
    with esquemas.dibujo() as d:
        # Fuente: tres fuentes horizontales con el − en el neutro n de la izquierda.
        elm.Line().at((0, filas['a'])).to((0, filas['c']))
        x_t, x_1 = 6.0, 12.0
        x_n = x_1 + 6.0
        for fase, y in filas.items():
            elm.Line().right().at((0, y)).length(1.5)
            elm.SourceV().right().label(f'$v_{fase}$', loc='bot', ofst=0.25)
            elm.Line().right().tox(x_t)
            nodo((x_t, y), f'${fase}$', loc='top', ofst=None, fontsize=22)
            elm.Line().right().at((x_t, y)).tox(x_1)
            esquemas.corriente(d, (x_t + 1.5, y), 'right', f'$i_{fase}$')
            # Carga electrónica: una fuente de corriente con las armónicas del ejemplo, de la línea al neutro N.
            elm.Line().right().at((x_1, y)).length(1.0)
            elm.SourceI().right()
            elm.Line().right().tox(x_n)
        nodo((0, filas['b']), '$n$', loc='left', ofst=None, fontsize=22)
        elm.Line().at((x_n, filas['a'])).to((x_n, filas['c']))
        nodo((x_n, filas['b']), '$N$', loc='right', ofst=None, fontsize=22)
        # Neutro: de N a n por debajo de la fila c; lleva la suma de las tres corrientes de fase.
        y_0 = filas['c'] - 2.1
        elm.Line().at((0, filas['c'])).to((0, y_0))
        elm.Line().right().tox(x_n)
        elm.Line().up().toy(filas['c'])
        elm.Dot().at((0, filas['c']))
        elm.Dot().at((x_n, filas['c']))
        esquemas.corriente(d, (x_t + 3.0, y_0), 'left', '$i_n = i_a + i_b + i_c$', loc='bot')
        secundario(3.0, filas['a'] + 1.6, 'red de 230/400 V, 50 Hz')
        secundario(x_1 + 3.0, filas['a'] + 1.6, 'cargas electrónicas iguales')
        secundario(x_1 + 3.0, filas['a'] + 0.9, '(datos supuestos)')
        secundario(x_t + 3.0, y_0 + 0.6, 'neutro')
    esquemas.guardar(d, destinos, 'esquema-neutro')


def esquema_capacitor(destinos: list[pathlib.Path]) -> None:
    """Ejemplo C (sección 17.5): barra con tensión de 50, 250 y 350 Hz, carga RL y capacitor en paralelo."""
    with esquemas.dibujo() as d:
        alto = 6.6
        # La tensión de la barra como tres fuentes en serie, una por armónica, con el + arriba.
        elm.SourceV().up().at((0, 0)).length(2.2).label('$v_1$: 230 V, 50 Hz', loc='top', ofst=0.25)
        elm.SourceV().up().length(2.2).label('$v_5$: 11.5 V, 250 Hz', loc='top', ofst=0.25)
        elm.SourceV().up().length(2.2).label('$v_7$: 8.05 V, 350 Hz', loc='top', ofst=0.25)
        x_c, x_l = 5.0, 9.5
        elm.Line().right().at((0, alto)).tox(x_l)
        esquemas.corriente(d, (1.2, alto), 'right', '$i$')
        esquemas.corriente(d, (x_c + 1.6, alto), 'right', '$i_{RL}$')
        elm.Dot().at((x_c, alto))
        elm.Line().down().at((x_c, alto)).length(1.8)
        esquemas.corriente(d, (x_c, alto - 0.3), 'down', '$i_C$', loc='bot')
        elm.Capacitor().down().length(3.0).label('150 µF', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().down().at((x_l, alto)).length(0.6)
        elm.Resistor().down().length(2.4).label('10 Ω', loc='bot')
        elm.Inductor().down().length(2.4).label('20 mH', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().at((x_l, 0)).tox(0)
        elm.Dot().at((x_c, 0))
        elm.Gap().down().at((x_c - 2.3, alto - 0.8)).to((x_c - 2.3, 0.8)).label(('+', '$v$', '−'), color=AZUL)
        secundario(x_l - 0.2, alto + 1.0, 'carga $RL$')
        secundario(x_c, alto + 1.0, 'capacitor')
        secundario(-3.2, -0.8, 'barra (datos supuestos)')
    esquemas.guardar(d, destinos, 'esquema-capacitor')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_rectificador(destinos)
        esquema_neutro(destinos)
        esquema_capacitor(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    gibbs(destinos)
    rectificador(destinos)
    neutro(destinos)
    conexion(destinos)
    senc(destinos)
    aliasing(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
