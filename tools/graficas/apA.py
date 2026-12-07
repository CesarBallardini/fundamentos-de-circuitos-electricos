"""Gráfica del apéndice A (ecuaciones simultáneas) a partir de la tabla de la grilla dispersa de los apuntes.

Uso: .venv/Scripts/python -I -X utf8 tools/graficas/apA.py slides/img/apA docs/apuntes/img/apA
"""

import pathlib
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

AZUL = '#257de0'
NARANJA = '#f47230'
AGUA = '#00b894'
GRIS = '#8a8a8a'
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

# Tabla de los apuntes: red en grilla cuadrada (datos supuestos), factorizada con scipy.sparse.linalg.splu.
BARRAS = [100, 1024, 10_000, 40_000]
NO_NULOS_Y = [460, 4992, 49_600, 199_200]
NO_NULOS_LU_RENGLONES = [1918, 64_574, 1_990_198, 15_960_398]
NO_NULOS_LU_COLAMD = [1426, 36_310, 635_750, 3_432_176]


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def almacenamiento(destinos):
    """Números que hay que guardar según el número de barras: Z_bus llena frente a los factores L y U dispersos."""
    llena = [n * n for n in BARRAS]
    fig, ax = plt.subplots(figsize=(9, 6.6))
    series = [
        (llena, r'$\mathbf{Z}_{\mathrm{bus}}$ llena, $n^2$', NARANJA, 'o'),
        (NO_NULOS_LU_RENGLONES, r'$\mathbf{L}+\mathbf{U}$, renglón por renglón', GRIS, 's'),
        (NO_NULOS_LU_COLAMD, r'$\mathbf{L}+\mathbf{U}$, orden COLAMD', AZUL, 'D'),
        (NO_NULOS_Y, r'$\mathbf{Y}_{\mathrm{bus}}$', AGUA, '^'),
    ]
    for valores, rotulo, color, marca in series:
        ax.plot(BARRAS, valores, color=color, marker=marca, markersize=9, linewidth=2.8, label=rotulo)
    n = BARRAS[-1]
    ax.annotate(
        r'$1.6 \times 10^{9}$',
        (n, llena[-1]),
        textcoords='offset points',
        xytext=(-12, 4),
        ha='right',
        color=NARANJA,
    )
    ax.annotate(
        r'$3.4 \times 10^{6}$',
        (n, NO_NULOS_LU_COLAMD[-1]),
        textcoords='offset points',
        xytext=(14, -44),
        ha='right',
        color=AZUL,
    )
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlim(70, 60_000)
    ax.set_ylim(2e2, 1e10)
    ax.set_xlabel('barras de la red, $n$')
    ax.set_ylabel('números guardados')
    ax.set_title('Grilla (datos supuestos): qué se guarda')
    ax.legend(loc='upper left', fontsize=16)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-almacenamiento.png')


def main():
    """Dibuja la gráfica en cada carpeta pasada como argumento."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    almacenamiento(destinos)


if __name__ == '__main__':
    main()
