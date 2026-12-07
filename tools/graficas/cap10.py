"""Gráficas del capítulo 10 a partir de los valores de los apuntes.

Uso: uv run --frozen python -I tools/graficas/cap10.py slides/img/cap10 docs/apuntes/img/cap10
"""

import cmath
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

# Red de tres barras de los ejemplos originales (132 kV, 50 Hz, ohmios por fase).
Z_KM = complex(0.12, 0.40)
LINEAS = {(0, 1): 80 * Z_KM, (0, 2): 120 * Z_KM, (1, 2): 50 * Z_KM}
X_GENERADOR = 25.0
X_RED_EXTERNA = 8.0
Z_CARGA = complex(200, 60)
B_BANCO = 1e-3


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def extremo(funcion, inferior, superior, signo=1.0, pasos=200):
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


def superposicion(destinos):
    """Ejemplo 10.6 del libro: las tres componentes de v_o y su suma en un período común de 2 pi s."""
    v_2 = 10 / (1 + 4j + (-5j * 4) / (4 - 5j))
    v_3 = 10j / (10j + 1 + (-2j * 4) / (4 - 2j)) * (-2j)

    def v_o(t):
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


def y_bus(h, con_banco=True):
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


def z_barra_2(h, con_banco=True):
    """Módulo de la impedancia vista desde la barra 2 a la armónica h."""
    return abs(np.linalg.inv(y_bus(h, con_banco))[1, 1])


def barrido_armonico(destinos):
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


def fuente(ax, x, y, radio=0.32):
    """Dibuja una fuente de tensión senoidal: un círculo con una onda adentro."""
    ax.add_patch(plt.Circle((x, y), radio, fill=False, color=TEXTO, lw=2.2))
    u = np.linspace(-0.6, 0.6, 60) * radio
    ax.plot(x + u, y + 0.35 * radio * np.sin(u / radio * math.pi / 0.6), color=TEXTO, lw=2.0)


def red_tres_barras(destinos):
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


def main():
    """Dibuja las gráficas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    superposicion(destinos)
    barrido_armonico(destinos)
    red_tres_barras(destinos)


if __name__ == '__main__':
    main()
