"""Gráfica y esquemas propios del apéndice A (ecuaciones simultáneas).

Gráfica (matplotlib, a partir de la tabla de la grilla dispersa de los apuntes): números guardados según las barras.
Esquema (schemdraw, estilo común de esquemas.py): la red de tres barras del capítulo 10 con la fuente alfa del
ejemplo de rango uno, dibujada con la misma función red_por_fase. El circuito por fase sin cambios no se copia: los
apuntes y el mazo usan img/cap10/esquema-red-tres-barras.png.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/apA.py slides/img/apA docs/apuntes/img/apA
"""

import pathlib
import sys
from typing import TYPE_CHECKING

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común y la red del capítulo 10 viven junto a este
# archivo. Importar cap10 cambia rcParams, pero la actualización de abajo fija las mismas claves con los valores de
# este apéndice, así que la gráfica no cambia.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esquemas  # noqa: E402
from cap10 import red_por_fase  # noqa: E402
from esquemas import elm  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from matplotlib.figure import Figure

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


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def almacenamiento(destinos: list[pathlib.Path]) -> None:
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


def esquema_compensacion_linea(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original de rango uno: la red completa con la fuente alfa entre las barras 3 y 2.

    La fuente inyecta alfa en la barra 2 y la saca de la barra 3, en paralelo con la línea 2-3, que sigue
    conectada: con el alfa correcto, las tensiones son las de la red sin la línea. Se dibuja por encima de la línea
    2-3, debajo de la 1-3, entre los tramos de conductor de las barras 2 (x de 8 a 9.5) y 3 (x de 16.5 a 18) que
    deja red_por_fase.
    """
    x_barra_2, x_barra_3, altura = 8.4, 17.2, 1.6
    with esquemas.dibujo() as d:
        red_por_fase(1)
        elm.Dot().at((x_barra_3, 0))
        elm.Line().up().at((x_barra_3, 0)).toy(altura)
        elm.Line().left().tox(14.3)
        elm.SourceI().left().label('$\\alpha$', loc='top', fontsize=24)
        elm.Line().left().tox(x_barra_2)
        elm.Line().down().toy(0)
        elm.Dot().at((x_barra_2, 0))
    esquemas.guardar(d, destinos, 'esquema-compensacion-linea-2-3')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de la gráfica."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_compensacion_linea(destinos)


def main() -> None:
    """Dibuja la gráfica y los esquemas en cada carpeta pasada como argumento."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    almacenamiento(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
