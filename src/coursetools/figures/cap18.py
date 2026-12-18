"""Gráficas del capítulo 18 a partir de los valores de los apuntes.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap18 slides/img/cap18 docs/apuntes/img/cap18
"""

import cmath
import math
import pathlib
import sys
from typing import TYPE_CHECKING, Any, overload

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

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
F_RED = 50.0
W_RED = 2 * math.pi * F_RED
T_RED = 1 / F_RED

# Falla de los ejemplos originales (datos supuestos de los capítulos 7 y 15): 10 kA eficaces simétricos, tau = 45 ms.
I_RMS = 10e3
I_M = math.sqrt(2) * I_RMS
TAU = 0.045

# Muestras por ciclo de la PMU del capítulo 14.
N_PMU = 48


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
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


def senc(x: float | np.ndarray) -> float | np.ndarray:
    """Función senc del libro: el seno de x dividido por x, que vale 1 en x = 0."""
    return np.sinc(np.asarray(x) / math.pi)


@overload
def i_falla(t: float) -> float: ...
@overload
def i_falla(t: np.ndarray) -> np.ndarray: ...
def i_falla(t: float | np.ndarray) -> float | np.ndarray:
    """Corriente de falla con asimetría máxima: Im (e^{-t/tau} - cos wt) para t >= 0."""
    return I_M * (np.exp(-np.asarray(t) / TAU) - np.cos(W_RED * np.asarray(t)))


def serie_a_transformada(destinos: list[pathlib.Path]) -> None:
    """Tren de pulsos A = 10, tau = 2 (capítulo 17): T cn sobre la envolvente A tau senc(w tau/2) para T = 10 y 40."""
    a, ancho = 10.0, 2.0
    w = np.linspace(-3.2 * math.pi, 3.2 * math.pi, 4001)
    envolvente = a * ancho * senc(w * ancho / 2)
    print(f'serie-a-transformada: F(0) = {a * ancho:.1f}; primeros ceros en w = ±{2 * math.pi / ancho:.6f} rad/s')
    fig, ejes = plt.subplots(2, 1, figsize=(8.6, 6.1), sharex=True)
    for ax, periodo, color in ((ejes[0], 10.0, NARANJA), (ejes[1], 40.0, AZUL)):
        w0 = 2 * math.pi / periodo
        n = np.arange(-int(3.2 * math.pi / w0), int(3.2 * math.pi / w0) + 1)
        t_cn = a * ancho * senc(n * w0 * ancho / 2)  # T * cn
        ax.plot(w, envolvente, color=TEXTO_2, lw=1.6, ls='--', label='A τ senc(ωτ/2)')
        ax.vlines(n * w0, 0, t_cn, color=color, lw=2.2)
        ax.plot(n * w0, t_cn, 'o', color=color, ms=5, label=f'T·cₙ, T = {periodo:.0f} s\n(ω₀ = {w0:.3f} rad/s)')
        ax.axhline(0, color=TEXTO_2, lw=0.8)
        ax.set_ylim(-6, 23)
        ax.set_ylabel('T·cₙ')
        ax.legend(loc='upper right', fontsize=15, handlelength=1.5, borderaxespad=0.2)
    ejes[1].set_xticks([-3 * math.pi, -2 * math.pi, -math.pi, 0, math.pi, 2 * math.pi, 3 * math.pi])
    ejes[1].set_xticklabels(['−3π', '−2π', '−π', '0', 'π', '2π', '3π'])
    ejes[1].set_xlabel('ω (rad/s)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-serie-a-transformada.png')


def cd_decreciente(destinos: list[pathlib.Path]) -> None:
    """Corriente de falla asimétrica en el tiempo y espectro de amplitud de su componente de cd (tau = 45 y 90 ms)."""
    t_p = raiz(lambda t: -math.exp(-t / TAU) / TAU + W_RED * math.sin(W_RED * t), 0.005, 0.0105)
    i_p = float(i_falla(t_p))
    f = np.logspace(-1, 3, 2000)
    espectro = {}
    for tau in (TAU, 2 * TAU):
        espectro[tau] = I_M * tau / np.sqrt(1 + (2 * math.pi * f * tau) ** 2)
    d50 = {tau: I_M * tau / math.sqrt(1 + (W_RED * tau) ** 2) for tau in espectro}
    f_c = 1 / (2 * math.pi * TAU)
    print(
        f'cd-decreciente: primer pico {i_p:.3f} A en t = {t_p * 1e3:.4f} ms ({i_p / I_M:.5f} Im); '
        f'D(0) = {I_M * TAU:.4f} A·s; |D(50 Hz)| = {d50[TAU]:.4f} (45 ms), {d50[2 * TAU]:.4f} (90 ms) A·s; '
        f'cortes {f_c:.4f} y {f_c / 2:.4f} Hz'
    )
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7.45))
    t = np.linspace(0, 0.1, 4001)
    ax1.plot(t * 1e3, i_falla(t) / 1e3, color=AZUL, lw=2.4, label='i(t)')
    ax1.plot(t * 1e3, I_M * np.exp(-t / TAU) / 1e3, color=NARANJA, lw=2.0, ls='--', label=r'cd: $I_m e^{-t/\tau}$')
    ax1.plot(t * 1e3, -I_M * np.cos(W_RED * t) / 1e3, color=TEXTO_2, lw=1.4, ls=':', label=r'ca: $-I_m \cos\omega t$')
    ax1.plot([t_p * 1e3], [i_p / 1e3], 'o', color=AZUL, ms=8)
    anotar(ax1, f'{i_p / 1e3:.2f} kA en {t_p * 1e3:.2f} ms', (t_p * 1e3, i_p / 1e3), (16, 25.5), fontsize=18)
    ax1.set_xlim(0, 100)
    ax1.set_ylim(-17, 32)
    ax1.set_xlabel('t (ms)')
    ax1.set_ylabel('corriente (kA)')
    ax1.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=18, ncol=3, handlelength=1.5, columnspacing=1)
    for tau, color in ((TAU, NARANJA), (2 * TAU, VIOLETA)):
        ax2.loglog(
            f, espectro[tau], color=color, lw=2.4, label=f'|D(f)|, τ = {tau * 1e3:.0f} ms (X/R = {W_RED * tau:.2f})'
        )
        ax2.plot([1 / (2 * math.pi * tau)], [I_M * tau / math.sqrt(2)], 'o', color=color, ms=7)
    ax2.loglog(f, I_M / (2 * math.pi * f), color=TEXTO_2, lw=1.2, ls=':', label=r'$I_m/\omega$')
    ax2.axvline(F_RED, color=AZUL, lw=1.2, ls='--')
    anotar(ax2, f'50 Hz:\n{d50[TAU]:.1f} y {d50[2 * TAU]:.1f} A·s', (F_RED, d50[TAU]), (70, 250), fontsize=18)
    anotar(ax2, f'corte {f_c:.2f} Hz', (f_c, I_M * TAU / math.sqrt(2)), (0.4, 120), fontsize=18)
    ax2.set_xlim(0.1, 1000)
    ax2.set_ylim(3, 2000)
    ax2.set_xlabel('f (Hz)')
    ax2.set_ylabel('|D(f)| (A·s)')
    ax2.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=18, ncol=2, handlelength=1.5, columnspacing=1)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-cd-decreciente.png')


def espectro_falla(w: float | np.ndarray, t_c: float) -> np.ndarray:
    """Transformada de la corriente de falla entre 0 y t_c: suma de tres términos (1 - e^{(p - jw)tc})/(jw - p)."""
    w = np.asarray(w, dtype=float)

    def termino(p: complex) -> np.ndarray:
        return (1 - np.exp((p - 1j * w) * t_c)) / (1j * w - p)

    return I_M * (termino(-1 / TAU) - 0.5 * termino(1j * W_RED) - 0.5 * termino(-1j * W_RED))


def energia_falla(destinos: list[pathlib.Path]) -> None:
    """Densidad espectral de energía de la corriente de falla despejada en el primer cero después de 100 ms."""
    t_c = raiz(lambda t: float(i_falla(t)), 0.1045, 0.1055)
    # I^2 t en el tiempo, forma cerrada
    a = 1 / TAU
    cd = I_M**2 * (1 - math.exp(-2 * a * t_c)) / (2 * a)
    ca = I_M**2 * (t_c / 2 + math.sin(2 * W_RED * t_c) / (4 * W_RED))
    cruz = -2 * I_M**2 * (math.exp(-a * t_c) * (-a * math.cos(W_RED * t_c) + W_RED * math.sin(W_RED * t_c)) + a)
    cruz /= a * a + W_RED * W_RED
    i2t = cd + ca + cruz
    # Parseval: energía por hertz en frecuencias positivas, 2|F(2 pi f)|^2; regla del punto medio (no toca 50 Hz)
    paso = 1e-3

    def banda(f_a: float, f_b: float) -> float:
        f_m = np.arange(f_a + paso / 2, f_b, paso)
        return float(np.sum(2 * np.abs(espectro_falla(2 * math.pi * f_m, t_c)) ** 2) * paso)

    e_bajas, e_medias = banda(0, 25), banda(25, 75)
    # pico de la densidad: derivada nula cerca de 50 Hz (por bisección sobre la diferencia centrada)
    dens = lambda f: 2 * abs(complex(espectro_falla(2 * math.pi * f, t_c))) ** 2  # noqa: E731
    h = 1e-4
    f_pico = raiz(lambda f: dens(f + h) - dens(f - h), 49.0 + 0.0123, 50.9 + 0.0123)
    print(
        f'energia-falla: t_c = {t_c * 1e3:.6f} ms; I²t = {i2t:.1f} A²s; 0–25 Hz {100 * e_bajas / i2t:.3f} %; '
        f'25–75 Hz {100 * e_medias / i2t:.3f} %; pico de la densidad {dens(f_pico):.1f} A²s/Hz en {f_pico:.4f} Hz; '
        f'densidad en 0 Hz {dens(0.0):.1f} A²s/Hz'
    )
    f = np.linspace(0.0005, 150.0005, 30001)
    d = 2 * np.abs(espectro_falla(2 * math.pi * f, t_c)) ** 2
    fig, ax = plt.subplots(figsize=(9.8, 5.3))
    ax.fill_between(f, d / 1e3, where=f <= 25, color=NARANJA, alpha=0.35, lw=0)
    ax.fill_between(f, d / 1e3, where=(f >= 25) & (f <= 75), color=AZUL, alpha=0.25, lw=0)
    ax.plot(f, d / 1e3, color=AZUL, lw=2.4)
    ax.text(6, 620, f'0–25 Hz:\n{100 * e_bajas / i2t:.1f} %', fontsize=17, color=TEXTO)
    ax.text(58, 700, f'25–75 Hz:\n{100 * e_medias / i2t:.1f} %', fontsize=17, color=TEXTO)
    anotar(ax, f'{dens(f_pico) / 1e3:.0f}·10³ A²s/Hz en {f_pico:.2f} Hz', (f_pico, dens(f_pico) / 1e3), (80, 1050))
    ax.set_xlim(0, 150)
    ax.set_ylim(0, 1200)
    ax.set_xlabel('f (Hz)')
    ax.set_ylabel('2|F(f)|² (10³ A²·s/Hz)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-energia-falla.png')


def aliasing(destinos: list[pathlib.Path]) -> None:
    """Armónica 25 muestreada con 24 muestras por ciclo y frecuencia aparente en función de la real."""
    fs = 24 * F_RED
    t = np.linspace(0, T_RED, 4001)
    n = np.arange(25)
    t_n = n / fs
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7.45))
    ax1.plot(t * 1e3, np.cos(25 * W_RED * t), color=TEXTO_2, lw=1.0, label='armónica 25 (1250 Hz)')
    ax1.plot(t * 1e3, np.cos(W_RED * t), color=NARANJA, lw=2.4, label='50 Hz con la misma fase')
    ax1.plot(t_n * 1e3, np.cos(25 * W_RED * t_n), 'o', color=AZUL, ms=9, label='muestras a 1200 Hz')
    ax1.set_xlim(0, 20)
    ax1.set_ylim(-1.15, 1.15)
    ax1.set_xlabel('t (ms)')
    ax1.set_ylabel('valor\nrelativo')
    ax1.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=18, ncol=2, handlelength=1.5, columnspacing=1)
    f = np.linspace(0, 2500, 5001)
    for n_ciclo, color in ((24, NARANJA), (48, AZUL)):
        fs_n = n_ciclo * F_RED
        aparente = np.abs(f - fs_n * np.round(f / fs_n))
        ax2.plot(f, aparente, color=color, lw=2.4, label=f'N = {n_ciclo} (fs = {fs_n:.0f} Hz)')
        a25 = abs(1250 - fs_n * round(1250 / fs_n))
        ax2.plot([1250], [a25], 'o', color=color, ms=9)
        print(f'aliasing: N = {n_ciclo}: la armónica 25 aparece en {a25:.0f} Hz')
    anotar(ax2, '25.ª → 50 Hz', (1250, 50), (1550, 30), fontsize=18)
    anotar(ax2, '25.ª → 1150 Hz', (1250, 1150), (1450, 1250), fontsize=18)
    ax2.set_xlim(0, 2500)
    ax2.set_ylim(0, 1500)
    ax2.set_xlabel('frecuencia real (Hz)')
    ax2.set_ylabel('frecuencia\naparente (Hz)')
    ax2.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=18, ncol=2, handlelength=1.5, columnspacing=1)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-aliasing.png')


def fasores_ventana() -> tuple[np.ndarray, np.ndarray]:
    """Fasor eficaz de la corriente de falla, referido a t = 0, con la DFT de un ciclo (N = 48).

    Una ventana por cada muestra hasta 200 ms; devuelve los instantes de fin de ventana y los fasores.
    La ventana que empieza en la muestra t0 abarca un ciclo, de t0 a t0 + T: su fin es t0 + T, un intervalo de
    muestreo después de su última muestra (la primera ventana va de 0 a 20 ms).
    """
    t_s = T_RED / N_PMU
    m = np.arange(0, int(round(0.2 / t_s)) + 1)
    muestras = i_falla(m * t_s)
    fase = np.exp(-2j * math.pi * np.arange(N_PMU) / N_PMU)
    fin, fasor = [], []
    for k in range(N_PMU - 1, len(m)):
        inicio = k - N_PMU + 1
        x = math.sqrt(2) / N_PMU * np.sum(muestras[inicio : k + 1] * fase)
        x *= cmath.exp(-2j * math.pi * inicio / N_PMU)
        fin.append(inicio * t_s + T_RED)
        fasor.append(x)
    return np.array(fin), np.array(fasor)


def dft_ciclo(destinos: list[pathlib.Path]) -> None:
    """Respuesta de la DFT de un ciclo como filtro y módulo estimado de la corriente de falla con N = 48."""
    f = np.linspace(-200, 400, 6001)
    h = np.abs(senc(math.pi * (f - F_RED) * T_RED))
    d = 1 / np.sqrt(1 + (2 * math.pi * f * TAU) ** 2)
    fin, fasor = fasores_ventana()
    modulo = np.abs(fasor)
    k_max, k_min = int(np.argmax(modulo)), int(np.argmin(modulo))
    print(
        f'dft-ciclo: máximo {modulo[k_max]:.2f} A (ventana que termina en {fin[k_max] * 1e3:.4f} ms); '
        f'mínimo {modulo[k_min]:.2f} A ({fin[k_min] * 1e3:.4f} ms); |H| en 25 Hz {abs(senc(-math.pi * 0.5)):.5f}'
    )
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7.45))
    ax1.plot(f, h, color=AZUL, lw=2.4, label='|H(f)| de la DFT de un ciclo')
    ax1.plot(f, d, color=NARANJA, lw=2.0, ls='--', label=f'|D(f)|/D(0), cd con τ = {TAU * 1e3:.0f} ms')
    for k in range(-4, 9):
        if k != 1:
            ax1.plot([k * F_RED], [0], 'o', color=AZUL, ms=6)
    ax1.set_xlim(-200, 400)
    ax1.set_ylim(0, 1.15)
    ax1.set_xlabel('f (Hz)')
    ax1.set_ylabel('valor\nrelativo')
    ax1.legend(loc='lower center', bbox_to_anchor=(0.5, 1.0), fontsize=18, handlelength=1.5)
    ax2.plot(fin * 1e3, modulo / 1e3, color=AZUL, lw=2.2, label='módulo estimado (N = 48)')
    ax2.axhline(I_RMS / 1e3, color=TEXTO_2, lw=1.4, ls='--', label='10 kA de régimen')
    ax2.plot([fin[k_max] * 1e3], [modulo[k_max] / 1e3], 'o', color=AZUL, ms=8)
    ax2.plot([fin[k_min] * 1e3], [modulo[k_min] / 1e3], 'o', color=AZUL, ms=8)
    anotar(ax2, f'{modulo[k_max] / 1e3:.2f} kA', (fin[k_max] * 1e3, modulo[k_max] / 1e3), (45, 11.1), fontsize=18)
    anotar(ax2, f'{modulo[k_min] / 1e3:.2f} kA', (fin[k_min] * 1e3, modulo[k_min] / 1e3), (60, 9.05), fontsize=18)
    ax2.set_xlim(19, 200)
    ax2.set_ylim(8.9, 11.5)
    ax2.set_xlabel('fin de la ventana de un ciclo (ms)')
    ax2.set_ylabel('|I| estimado\n(kA)')
    ax2.legend(loc='upper right', fontsize=18, handlelength=1.5)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-dft-ciclo.png')


def tve_ventana(destinos: list[pathlib.Path]) -> None:
    """TVE y error de módulo del fasor de la corriente de falla según dónde termina la ventana de un ciclo."""
    fin, fasor = fasores_ventana()
    verdadero = -I_RMS  # 10 kA eficaces a 180°
    tve = np.abs(fasor - verdadero) / I_RMS
    err_mod = np.abs(np.abs(fasor) - I_RMS) / I_RMS
    # El TVE decae como e^{-t0/tau}: cruza el 1 % en t0 = tau ln(TVE0 / 0.01), y la ventana termina un ciclo después.
    t_1 = TAU * math.log(tve[0] / 0.01) + T_RED
    ultimo_mod = fin[np.nonzero(err_mod >= 0.01)[0][-1]]
    print(
        f'tve-ventana: TVE de la primera ventana {100 * tve[0]:.3f} %; baja del 1 % en ventanas que terminan después '
        f'de {t_1 * 1e3:.2f} ms; el error de módulo pasa del 1 % por última vez en la ventana que termina en '
        f'{ultimo_mod * 1e3:.4f} ms'
    )
    fig, ax = plt.subplots(figsize=(9, 4.9))
    ax.semilogy(fin * 1e3, 100 * tve, color=AZUL, lw=2.6, label='TVE')
    ax.semilogy(fin * 1e3, 100 * np.maximum(err_mod, 1e-4), color=NARANJA, lw=1.8, label='|error de módulo|')
    ax.axhline(1, color=TEXTO_2, lw=1.4, ls='--')
    ax.plot([t_1 * 1e3], [1], 'o', color=AZUL, ms=9)
    anotar(ax, f'TVE = 1 % en {t_1 * 1e3:.1f} ms', (t_1 * 1e3, 1), (140, 3.5))
    anotar(ax, f'{100 * tve[0]:.2f} %', (fin[0] * 1e3, 100 * tve[0]), (35, 14))
    ax.set_xlim(19, 200)
    ax.set_ylim(0.1, 20)
    ax.set_yticks([0.1, 0.3, 1, 3, 10])
    ax.set_yticklabels(['0.1', '0.3', '1', '3', '10'])
    ax.set_xlabel('fin de la ventana de un ciclo (ms)')
    ax.set_ylabel('error (%)')
    ax.legend(loc='upper right', fontsize=15)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-tve-ventana.png')


def main() -> None:
    """Dibuja las gráficas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    serie_a_transformada(destinos)
    cd_decreciente(destinos)
    energia_falla(destinos)
    aliasing(destinos)
    dft_ciclo(destinos)
    tve_ventana(destinos)


if __name__ == '__main__':
    main()
