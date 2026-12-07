"""Gráficas del apéndice B (números complejos) a partir de los valores de los apuntes.

Uso: .venv/Scripts/python -I -X utf8 tools/graficas/apB.py slides/img/apB docs/apuntes/img/apB
"""

import cmath
import math
import pathlib
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402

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

A = cmath.rect(1, math.radians(120))

# Red de tres barras del capítulo 10 (fasores de pico por fase, datos supuestos allí).
Z12, Z13, Z23, ZC = 9.6 + 32j, 14.4 + 48j, 6 + 20j, 200 + 60j


def tensiones_red():
    """Resuelve la red de tres barras del capítulo 10 y devuelve V2 y V3 en kV."""
    y12, y13, y23 = 1 / Z12, 1 / Z13, 1 / Z23
    y_bus = np.array(
        [
            [y12 + y13 + 1 / 25j, -y12, -y13],
            [-y12, y12 + y23 + 1 / ZC + 1e-3j, -y23],
            [-y13, -y23, y13 + y23 + 1 / 8j],
        ]
    )
    i_bus = np.array([112e3 * cmath.exp(1j * math.radians(6)) / 25j, 0, 108e3 / 8j])
    v = np.linalg.solve(y_bus, i_bus) / 1e3
    return complex(v[1]), complex(v[2])


def polar(modulo, angulo_grados):
    """Número complejo a partir de módulo y ángulo en grados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def flecha(ax, origen, fin, color, ancho=3.0, estilo='-', cabeza=22):
    """Dibuja un fasor como flecha entre dos puntos del plano complejo."""
    ax.add_patch(
        FancyArrowPatch(
            (origen.real, origen.imag),
            (fin.real, fin.imag),
            arrowstyle='-|>',
            mutation_scale=cabeza,
            color=color,
            linewidth=ancho,
            linestyle=estilo,
            shrinkA=0,
            shrinkB=0,
        )
    )


def operador_a(destinos):
    """Los fasores 1, a y a² desde el origen, y su suma punta con cola, que cierra un triángulo."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.4))
    for ax in (ax1, ax2):
        ax.set_aspect('equal')
        ax.axhline(0, color=TEXTO_2, linewidth=1)
        ax.axvline(0, color=TEXTO_2, linewidth=1)
        ax.set_xlabel('Re')
        ax.set_ylabel('Im')

    theta = np.linspace(0, 2 * np.pi, 200)
    ax1.plot(np.cos(theta), np.sin(theta), color=GRILLA, linewidth=2)
    for z, rotulo, color in (
        (1, '$1$', AZUL),
        (A, r'$a = 1\angle 120^\circ$', NARANJA),
        (A * A, r'$a^2 = 1\angle 240^\circ$', AGUA),
    ):
        z = complex(z)
        flecha(ax1, 0j, z, color)
        ax1.annotate(
            rotulo,
            (z.real, z.imag),
            textcoords='offset points',
            xytext=(8, 4 if z.imag >= 0 else -22) if z.real > 0 else (14, 0 if z.imag >= 0 else -10),
            ha='left',
            color=color,
        )
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.3, 1.3)
    ax1.set_title('Los tres fasores')

    p0, p1, p2 = 0j, 1 + 0j, 1 + A
    flecha(ax2, p0, p1, AZUL)
    flecha(ax2, p1, p2, NARANJA)
    flecha(ax2, p2, p2 + A * A, AGUA)
    ax2.annotate('$1$', (0.5, 0), textcoords='offset points', xytext=(0, -26), ha='center', color=AZUL)
    ax2.annotate(
        '$+a$', ((p1 + p2).real / 2, (p1 + p2).imag / 2), textcoords='offset points', xytext=(10, 0), color=NARANJA
    )
    ax2.annotate(
        '$+a^2$', ((p2).real / 2, (p2).imag / 2), textcoords='offset points', xytext=(-22, 4), ha='right', color=AGUA
    )
    ax2.set_xlim(-0.5, 1.5)
    ax2.set_ylim(-0.4, 1.2)
    ax2.set_title('Punta con cola: $1 + a + a^2 = 0$')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-operador-a.png')


def redondeo_caida(destinos):
    """La caída V2 - V3 y el error que deja calcularla con valores redondeados en polar o en rectangular."""
    v2, v3 = tensiones_red()
    caida = v2 - v3

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.4), gridspec_kw={'width_ratios': [1, 1.1]})

    flecha(ax1, 0j, v2, AZUL)
    flecha(ax1, 0j, v3, NARANJA)
    flecha(ax1, v3, v2, TEXTO, ancho=2.5, cabeza=16)
    ax1.annotate(
        r'$\mathbf{V}_2 = 106.27\angle{-2.84^\circ}$',
        (v2.real, v2.imag),
        textcoords='offset points',
        xytext=(-10, -34),
        ha='right',
        color=AZUL,
    )
    ax1.annotate(
        r'$\mathbf{V}_3 = 107.94\angle{-0.56^\circ}$',
        (v3.real, v3.imag),
        textcoords='offset points',
        xytext=(-10, 14),
        ha='right',
        color=NARANJA,
    )
    ax1.annotate(
        r'$\mathbf{V}_2 - \mathbf{V}_3$' + '\n4.587 kV',
        (v2.real, (v2.imag + v3.imag) / 2),
        textcoords='offset points',
        xytext=(14, 0),
        va='center',
        color=TEXTO,
        fontsize=15,
    )
    ax1.set_xlim(0, 122)
    ax1.set_ylim(-20, 14)
    ax1.set_aspect('equal')
    ax1.set_xlabel('Re (kV)')
    ax1.set_ylabel('Im (kV)')
    ax1.set_title('Dos barras: fasores casi iguales')

    s_carga = 0.5 * v2 * (v2 / ZC).conjugate()
    s_carga_red = 0.5 * polar(106.3, -2.8) * polar(509.0e-3, -19.5).conjugate()
    casos = [
        ('resta, polar\n(ángulo con 0.01°)', polar(106.27, -2.84) - polar(107.94, -0.56), caida, NARANJA),
        ('resta, polar\n(ángulo con 0.1°)', polar(106.3, -2.8) - polar(107.9, -0.6), caida, NARANJA),
        ('resta, rectangular\n(0.1 kV)', (106.1 - 5.3j) - (107.9 - 1.1j), caida, AZUL),
        ('producto V I*, polar\n(ángulo con 0.1°)', s_carga_red, s_carga, AGUA),
    ]
    errores = [abs(aprox - exacto) / abs(exacto) * 100 for _, aprox, exacto, _ in casos]
    posiciones = np.arange(len(casos))[::-1]
    ax2.barh(posiciones, errores, color=[c for *_, c in casos], height=0.6)
    for y, e in zip(posiciones, errores, strict=True):
        ax2.annotate(f'{e:.2f} %', (e, y), textcoords='offset points', xytext=(6, -6), color=TEXTO)
    ax2.set_yticks(posiciones, [nombre for nombre, *_ in casos], fontsize=15)
    ax2.set_xlim(0, 4.8)
    ax2.set_xlabel('error relativo del resultado (%)')
    ax2.grid(axis='y', visible=False)
    ax2.set_title('Error con datos redondeados')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-redondeo-caida.png')


def main():
    """Dibuja las gráficas en cada carpeta pasada como argumento."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    operador_a(destinos)
    redondeo_caida(destinos)


if __name__ == '__main__':
    main()
