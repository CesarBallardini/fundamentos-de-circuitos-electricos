"""Gráficas del capítulo 19 a partir de los valores de los apuntes.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap19.py slides/img/cap19 docs/apuntes/img/cap19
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

# Línea 1-3 de la red de tres barras (capítulo 10), con la susceptancia supuesta de los apuntes del capítulo 19.
Z_KM = complex(0.12, 0.40)
B_KM = 2.8e-6
LARGO = 120.0
V_NOM = 132e3

# Red de tres barras (capítulo 10): valores de pico por fase, 50 Hz.
LINEAS = {(0, 1): 80 * Z_KM, (0, 2): 120 * Z_KM, (1, 2): 50 * Z_KM}
E_G = 112e3 * cmath.exp(1j * math.radians(6))
E_R = 108e3
V_PICO_NOM = 107.78e3


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def abcd_pi(largo):
    """Parámetros de transmisión del modelo π nominal de una línea de largo dado (km)."""
    z, y = Z_KM * largo, 1j * B_KM * largo
    a = 1 + z * y / 2
    return a, z, y * (1 + z * y / 4), a


def tension_receptor(p_w, fp, capacitiva=False, v_s=V_NOM):
    """Tensión entre fases en el receptor (V) con la del emisor fija, para una carga P con factor de potencia fp."""
    a, b, _, _ = abcd_pi(LARGO)
    q = p_w * math.tan(math.acos(fp)) * (-1 if capacitiva else 1)
    s_fase = complex(p_w, q) / 3
    v_s_fase = v_s / math.sqrt(3)

    def emisor(u):
        return abs(a * u + b * (s_fase / u).conjugate())

    # Raíz superior (la de operación): se baja desde una tensión alta hasta el primer cruce y se refina por bisección.
    alto = 1.5 * v_s_fase
    paso = 0.002 * v_s_fase
    bajo = alto - paso
    while emisor(bajo) > v_s_fase:
        alto, bajo = bajo, bajo - paso
        if bajo < 0.2 * v_s_fase:
            return float('nan')
    for _ in range(200):
        medio = (alto + bajo) / 2
        if emisor(medio) > v_s_fase:
            alto = medio
        else:
            bajo = medio
    return (alto + bajo) / 2 * math.sqrt(3)


def linea_pi(destinos):
    """Tensión del receptor en función de la carga y efecto Ferranti en función del largo."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.6))
    potencias = np.linspace(0, 80e6, 161)
    for fp, cap, color, rotulo in (
        (0.95, True, AGUA, 'fp 0.95 capacitivo'),
        (1.0, False, AZUL, 'fp 1'),
        (0.95, False, NARANJA, 'fp 0.95 inductivo'),
    ):
        v = [tension_receptor(p, fp, cap) / 1e3 for p in potencias]
        ax1.plot(potencias / 1e6, v, color=color, lw=2.6, label=rotulo)
    v_vacio = tension_receptor(0.0, 1.0) / 1e3
    print(f'Ferranti, 120 km, emisor a 132 kV: {v_vacio:.2f} kV en el receptor en vacío')
    for p in (40e6,):
        print(f'receptor con {p / 1e6:.0f} MW fp 0.95 ind.: {tension_receptor(p, 0.95) / 1e3:.2f} kV')
    ax1.axhline(132, color=TEXTO_2, lw=1.4, ls='--')
    ax1.text(79, 132.4, 'emisor: 132 kV', ha='right', va='bottom', fontsize=15, color=TEXTO_2)
    ax1.plot([0], [v_vacio], 'o', color=TEXTO, ms=8)
    ax1.annotate(
        f'vacío: {v_vacio:.2f} kV\n(efecto Ferranti)',
        xy=(0, v_vacio),
        xytext=(8, 135.6),
        fontsize=15,
        color=TEXTO,
        arrowprops={'arrowstyle': '-|>', 'color': TEXTO, 'lw': 1.4},
    )
    ax1.set_xlabel('potencia de la carga (MW)')
    ax1.set_ylabel('tensión del receptor (kV entre fases)')
    ax1.set_xlim(0, 80)
    ax1.set_ylim(104, 141)
    ax1.legend(loc='lower left', fontsize=15)
    ax1.set_title('línea de 120 km, emisor fijo', fontsize=17)

    largos = np.linspace(1, 400, 400)
    pi_nom = [(1 / abs(abcd_pi(km)[0]) - 1) * 100 for km in largos]
    gamma = cmath.sqrt(Z_KM * 1j * B_KM)
    distrib = [(1 / abs(cmath.cosh(gamma * km)) - 1) * 100 for km in largos]
    ax2.plot(largos, pi_nom, color=AZUL, lw=2.6, label='π nominal')
    ax2.plot(largos, distrib, color=NARANJA, lw=2.2, ls='--', label='parámetros distribuidos')
    for km in (120, 300):
        r = (1 / abs(abcd_pi(km)[0]) - 1) * 100
        rd = (1 / abs(cmath.cosh(gamma * km)) - 1) * 100
        print(f'Ferranti {km} km: π nominal {r:.3f} %, distribuida {rd:.3f} %')
        ax2.plot([km], [r], 'o', color=TEXTO, ms=7)
        ax2.annotate(f'{km} km: {r:.2f} %', xy=(km, r), xytext=(km - 105, r + 1.6), fontsize=15, color=TEXTO)
    ax2.set_xlabel('largo de la línea (km)')
    ax2.set_ylabel('subida de tensión en vacío (%)')
    ax2.set_xlim(0, 400)
    ax2.set_ylim(0, 10.5)
    ax2.legend(loc='upper left', fontsize=15)
    ax2.set_title('efecto Ferranti y largo', fontsize=17)
    fig.text(
        0.99,
        0.01,
        'datos supuestos: 0.12 + j0.40 Ω/km, 2.8 µS/km, 50 Hz',
        ha='right',
        va='bottom',
        fontsize=13,
        color=TEXTO_2,
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    guardar(fig, destinos, 'grafica-linea-pi.png')


def y_bus(sin=None):
    """Matriz de admitancias de barra de la red de tres barras, armada rama por rama; sin = línea abierta."""
    y = np.zeros((3, 3), complex)
    for (k, m), z in LINEAS.items():
        if (k, m) == sin:
            continue
        a = np.zeros(3)
        a[k], a[m] = 1, -1
        y += np.outer(a, a) / z
    y[0, 0] += 1 / 25j
    y[2, 2] += 1 / 8j
    y[1, 1] += 1 / complex(200, 60) + 1e-3j
    return y


def estado(sin=None):
    """Tensiones de barra y corrientes de línea (fasores de pico) con la línea `sin` abierta."""
    v = np.linalg.solve(y_bus(sin), np.array([E_G / 25j, 0, E_R / 8j]))
    corrientes = {km: (v[km[0]] - v[km[1]]) / z for km, z in LINEAS.items() if km != sin}
    return v, corrientes


def diagrama(ax, v, corrientes, sin, titulo):
    """Dibuja la red con las tensiones de barra y las corrientes de línea."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0.3, 6.0)
    ax.set_aspect('equal')
    ax.axis('off')
    barras = {0: (2.0, 4.6), 1: (5.0, 1.6), 2: (8.0, 4.6)}
    for (k, m), _ in LINEAS.items():
        (x1, y1), (x2, y2) = barras[k], barras[m]
        abierta = (k, m) == sin
        ax.plot(
            [x1, x2],
            [y1, y2],
            color=TEXTO_2 if abierta else AZUL,
            lw=2.0 if abierta else 3.2,
            ls=(0, (4, 3)) if abierta else '-',
            zorder=1,
        )
        xm, ym = (x1 + x2) / 2, (y1 + y2) / 2
        if abierta:
            texto = 'abierta'
            color = TEXTO_2
        else:
            texto = f'{abs(corrientes[(k, m)]):.0f} A'
            color = AZUL
        if (k, m) == (0, 2):
            ax.text(xm, ym + 0.22, texto, ha='center', va='bottom', fontsize=20, color=color)
        elif (k, m) == (0, 1):
            ax.text(xm - 0.25, ym, texto, ha='right', va='center', fontsize=20, color=color)
        else:
            ax.text(xm + 0.25, ym, texto, ha='left', va='center', fontsize=20, color=color)
    for k, (x, y) in barras.items():
        ax.plot([x - 0.55, x + 0.55], [y, y], color=TEXTO, lw=7, solid_capstyle='butt', zorder=3)
        mod = abs(v[k])
        ang = math.degrees(cmath.phase(v[k]))
        # Signo menos tipográfico (U+2212) en los ángulos, como en el texto de los apuntes.
        rot = f'{k + 1}: {mod / 1e3:.2f}∠{ang:.2f}° kV\n({mod / V_PICO_NOM * 100:.1f} %)'.replace('-', '−')
        if k == 1:
            ax.text(x, y - 0.3, rot, ha='center', va='top', fontsize=19, color=TEXTO)
        else:
            ax.text(x, y + 0.3, rot, ha='center', va='bottom', fontsize=19, color=TEXTO)
    ax.set_title(titulo, fontsize=21)


def apertura_linea(destinos):
    """La red de tres barras antes y después de abrir la línea 2-3."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.8))
    v0, c0 = estado()
    v1, c1 = estado((1, 2))
    for k in range(3):
        print(f'barra {k + 1}: {abs(v0[k]) / 1e3:.2f} kV -> {abs(v1[k]) / 1e3:.2f} kV')
    for km in c0:
        despues = f'{abs(c1[km]):.1f}' if km in c1 else 'abierta'
        print(f'línea {km[0] + 1}-{km[1] + 1}: {abs(c0[km]):.1f} A -> {despues}')
    diagrama(ax1, v0, c0, None, 'red completa')
    diagrama(ax2, v1, c1, (1, 2), 'línea 2-3 abierta')
    fig.text(
        0.99,
        0.01,
        'datos supuestos (capítulo 10): 132 kV, 50 Hz, por fase, valores de pico; % de 107.78 kV',
        ha='right',
        va='bottom',
        fontsize=15,
        color=TEXTO_2,
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    guardar(fig, destinos, 'grafica-apertura-linea.png')


def main():
    """Dibuja las gráficas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    linea_pi(destinos)
    apertura_linea(destinos)


if __name__ == '__main__':
    main()
