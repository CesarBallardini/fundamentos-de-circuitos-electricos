"""Gráficas del capítulo 7 a partir de las fórmulas de los apuntes.

Uso: uv run --frozen python -I tools/graficas/cap07.py slides/img/cap07 docs/apuntes/img/cap07
"""

import math
import pathlib
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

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


def ejemplo_7_11(destinos):
    """v(t) e i(t) del ejemplo 7.11: v continua, i salta de -1 A a 2 A en t = 0."""
    t_neg = np.linspace(-2.5, 0, 50)
    t_pos = np.linspace(0, 8, 400)
    v_pos = 20 - 10 * np.exp(-0.6 * t_pos)
    i_pos = 1 + np.exp(-0.6 * t_pos)

    fig, (ax_v, ax_i) = plt.subplots(2, 1, figsize=(6.2, 6.0), sharex=True)
    ax_v.plot(t_neg, np.full_like(t_neg, 10.0), color=AZUL, lw=2.5)
    ax_v.plot(t_pos, v_pos, color=AZUL, lw=2.5)
    ax_v.axhline(20, color=TEXTO_2, lw=1, ls='--')
    ax_v.set_ylabel('$v$ (V)')
    ax_v.set_ylim(0, 23)
    ax_v.text(8, 21, '$v(\\infty) = 20$ V', ha='right', va='bottom', color=TEXTO, fontsize=19)
    ax_v.text(-2.4, 11, '10 V', ha='left', va='bottom', color=TEXTO, fontsize=19)
    ax_v.text(1.0, 6.5, '$v$ continua en $t = 0$', color=TEXTO, fontsize=19)

    ax_i.plot(t_neg, np.full_like(t_neg, -1.0), color=NARANJA, lw=2.5)
    ax_i.plot(t_pos, i_pos, color=NARANJA, lw=2.5)
    ax_i.plot([0, 0], [-1, 2], color=NARANJA, lw=1.2, ls=':')
    ax_i.plot([0], [-1], 'o', color=NARANJA, mfc='white', ms=8)
    ax_i.plot([0], [2], 'o', color=NARANJA, ms=8)
    ax_i.axhline(1, color=TEXTO_2, lw=1, ls='--')
    ax_i.set_ylabel('$i$ (A)')
    ax_i.set_ylim(-2.1, 2.6)
    ax_i.set_xlabel('$t$ (s)')
    ax_i.text(0.25, 2.05, '$i(0^+) = 2$ A', color=TEXTO, fontsize=19)
    ax_i.text(-2.4, -1.25, '$i(0^-) = -1$ A', color=TEXTO, fontsize=19, va='top')
    ax_i.set_xticks([-2, 0, 2, 4, 6, 8])
    ax_i.text(8, 1.1, '$i(\\infty) = 1$ A', ha='right', va='bottom', color=TEXTO, fontsize=19)
    ax_i.set_xlim(-2.5, 8)

    fig.tight_layout()
    for carpeta in destinos:
        fig.savefig(carpeta / 'grafica-ejemplo-7-11.png', dpi=150)
    plt.close(fig)


def cortocircuito(destinos):
    """Corriente de cortocircuito con falla en el cruce por cero de la tensión (alfa = 0)."""
    v_fase = 13_200 / math.sqrt(3)
    v_m = math.sqrt(2) * v_fase
    z = v_fase / 10_000
    x_sobre_r = 14.14
    r = z / math.sqrt(1 + x_sobre_r**2)
    omega = 2 * math.pi * 50
    l_henry = x_sobre_r * r / omega
    tau_seconds = l_henry / r
    i_m = v_m / z
    theta = math.atan(x_sobre_r)

    t_seconds = np.linspace(0, 0.120, 4000)
    i_ca = i_m * np.sin(omega * t_seconds - theta) / 1000
    i_cd = i_m * math.sin(theta) * np.exp(-t_seconds / tau_seconds) / 1000
    i_total = i_ca + i_cd
    t_ms = t_seconds * 1000

    # El pico es el cero de di/dt en el primer semiciclo; se busca por bisección, no en la grilla de muestreo.
    def derivada(t):
        return omega * math.cos(omega * t - theta) - math.sin(theta) / tau_seconds * math.exp(-t / tau_seconds)

    t_a, t_b = 0.005, 0.015
    for _ in range(60):
        t_medio = (t_a + t_b) / 2
        if derivada(t_a) * derivada(t_medio) <= 0:
            t_b = t_medio
        else:
            t_a = t_medio
    t_pico_seconds = (t_a + t_b) / 2
    i_pico = i_m * (
        math.sin(omega * t_pico_seconds - theta) + math.sin(theta) * math.exp(-t_pico_seconds / tau_seconds)
    )
    i_pico /= 1000
    t_pico_ms = t_pico_seconds * 1000
    i_cd_50 = i_m * math.sin(theta) * math.exp(-0.050 / tau_seconds) / 1000
    print(
        f'tau = {tau_seconds * 1000:.2f} ms, Im = {i_m / 1000:.3f} kA, theta = {math.degrees(theta):.2f} grados, '
        f'pico = {i_pico:.2f} kA en {t_pico_ms:.2f} ms, cd a 50 ms = {i_cd_50:.2f} kA'
    )

    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.plot(t_ms, i_ca, color=AGUA, lw=1.8, ls='--', label='componente de ca')
    ax.plot(t_ms, i_cd, color=NARANJA, lw=2.2, label='componente de cd')
    ax.plot(t_ms, i_total, color=AZUL, lw=2.5, label='corriente total $i(t)$')
    ax.axhline(0, color=TEXTO_2, lw=1)
    ax.plot([t_pico_ms], [i_pico], 'o', color=AZUL, ms=8)
    ax.annotate(
        f'pico {i_pico:.1f} kA\n($t$ = {t_pico_ms:.2f} ms)',
        xy=(t_pico_ms, i_pico),
        xytext=(15, 25.5),
        fontsize=19,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.axvline(50, color=TEXTO_2, lw=1, ls=':')
    ax.plot([50], [i_cd_50], 'o', color=NARANJA, ms=8)
    ax.annotate(
        f'separación de contactos:\ncd = {i_cd_50:.2f} kA a 50 ms',
        xy=(50, i_cd_50),
        xytext=(54, 24.5),
        fontsize=19,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.set_xlim(0, 120)
    ax.set_ylim(-20, 34)
    ax.set_xlabel('$t$ (ms)')
    ax.set_ylabel('corriente (kA)')
    fig.legend(loc='upper center', ncol=3, fontsize=17, handlelength=1.6, columnspacing=1.2, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    for carpeta in destinos:
        fig.savefig(carpeta / 'grafica-cortocircuito.png', dpi=150)
    plt.close(fig)


def main():
    """Dibuja las gráficas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    ejemplo_7_11(destinos)
    cortocircuito(destinos)


if __name__ == '__main__':
    main()
