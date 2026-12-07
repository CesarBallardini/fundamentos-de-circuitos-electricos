"""Gráficas del capítulo 12 a partir de los valores de los apuntes (fasores eficaces).

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap12.py slides/img/cap12 docs/apuntes/img/cap12
"""

import cmath
import math
import pathlib
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Arc, FancyArrowPatch  # noqa: E402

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

# Red de 220/380 V, 50 Hz, secuencia abc (valores eficaces).
F_RED = 50.0
OMEGA_RED = 2 * math.pi * F_RED
V_FASE = 220.0
A = cmath.rect(1, math.radians(120))
V_AN = complex(V_FASE, 0)
V_BN = V_FASE * A**2
V_CN = V_FASE * A

# Carga del ejemplo del banco de capacitores (antes de corregir): 150 kW con fp 0.75.
P_TOTAL = 150e3
FP = 0.75

# Carga desbalanceada del ejemplo del neutro cortado.
Z_A = 11.0
Z_B = 22.0
Z_C = (220**2 / 3300) * cmath.exp(1j * math.acos(0.8))


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def flecha(ax, origen, fin, color, ancho=3.0, estilo='-', cabeza=24):
    """Dibuja un fasor como flecha entre dos puntos del plano complejo."""
    ax.add_patch(
        FancyArrowPatch(
            (origen.real, origen.imag),
            (fin.real, fin.imag),
            arrowstyle='-|>',
            mutation_scale=cabeza,
            color=color,
            lw=ancho,
            linestyle=estilo,
            shrinkA=0,
            shrinkB=0,
        )
    )


def plano(ax, limite, unidad='V'):
    """Ejes cuadrados centrados en el origen, sin grilla."""
    ax.set_xlim(-limite, limite)
    ax.set_ylim(-limite, limite)
    ax.set_aspect('equal')
    ax.grid(False)
    ax.axhline(0, color=GRILLA, lw=1.2, zorder=0)
    ax.axvline(0, color=GRILLA, lw=1.2, zorder=0)
    ax.set_xlabel(f'Re ({unidad})')
    ax.set_ylabel(f'Im ({unidad})')


def fasores_fase_linea(destinos):
    """Tensiones de fase y de línea de una red de 220/380 V en secuencia abc."""
    fases = {'an': V_AN, 'bn': V_BN, 'cn': V_CN}
    lineas = {'ab': V_AN - V_BN, 'bc': V_BN - V_CN, 'ca': V_CN - V_AN}
    for nombre, v in lineas.items():
        print(f'fasores: V{nombre} = {abs(v):.2f} V a {math.degrees(cmath.phase(v)):.1f}°')

    fig, ax = plt.subplots(figsize=(8.5, 8.5))
    plano(ax, 430)
    puntas = {'a': V_AN, 'b': V_BN, 'c': V_CN}
    # Triángulo de las tensiones de línea entre las puntas de las de fase.
    for inicio, fin in (('b', 'a'), ('c', 'b'), ('a', 'c')):
        flecha(ax, puntas[inicio], puntas[fin], NARANJA, ancho=1.8, estilo='--')
    for nombre, v in fases.items():
        flecha(ax, 0j, v, AZUL)
        desplazamiento = v / abs(v) * 38
        ax.text(
            (v + desplazamiento).real,
            (v + desplazamiento).imag,
            f'$\\mathbf{{V}}_{{{nombre}}}$',
            color=AZUL,
            ha='center',
            va='center',
        )
    for nombre, v in lineas.items():
        flecha(ax, 0j, v, NARANJA)
        desplazamiento = v / abs(v) * 40
        ax.text(
            (v + desplazamiento).real,
            (v + desplazamiento).imag,
            f'$\\mathbf{{V}}_{{{nombre}}}$',
            color=NARANJA,
            ha='center',
            va='center',
        )
    ax.add_patch(Arc((0, 0), 260, 260, theta1=0, theta2=30, color=TEXTO_2, lw=1.5))
    ax.text(150, 38, '30°', color=TEXTO_2, fontsize=16)
    ax.set_title('220/380 V, secuencia abc: fase 220 V, línea 381.1 V', fontsize=16, color=TEXTO)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-fasores-fase-linea.png')


def potencia_instantanea(destinos):
    """Tensiones de fase y potencia instantánea por fase y total de una carga balanceada."""
    theta = math.acos(FP)
    s_fase = P_TOTAL / FP / 3
    i_fase = s_fase / V_FASE
    v_pico = math.sqrt(2) * V_FASE
    # Extremos exactos de p_fase = S(cos θ + cos(2ωt − θ)).
    p_max = s_fase * (math.cos(theta) + 1)
    p_min = s_fase * (math.cos(theta) - 1)
    print(
        f'potencia: V pico {v_pico:.2f} V, I pico {math.sqrt(2) * i_fase:.2f} A, '
        f'p fase máx {p_max / 1e3:.2f} kW, mín {p_min / 1e3:.2f} kW, total {3 * s_fase * FP / 1e3:.2f} kW'
    )

    t = np.linspace(0, 0.04, 2000)
    fig, (ax_v, ax_p) = plt.subplots(2, 1, figsize=(12, 8.5), sharex=True)
    colores = (AZUL, NARANJA, AGUA)
    total = np.zeros_like(t)
    for k, (nombre, color) in enumerate(zip('abc', colores, strict=True)):
        desfase = -2 * math.pi * k / 3
        v = v_pico * np.cos(OMEGA_RED * t + desfase)
        i = math.sqrt(2) * i_fase * np.cos(OMEGA_RED * t + desfase - theta)
        p = v * i
        total += p
        ax_v.plot(t * 1e3, v, color=color, lw=2.2, label=f'$v_{{{nombre}n}}$')
        ax_p.plot(t * 1e3, p / 1e3, color=color, lw=1.8, label=f'$p_{nombre}$')
    ax_p.plot(t * 1e3, total / 1e3, color=TEXTO, lw=3, label='$p_a + p_b + p_c$')
    ax_v.set_ylabel('tensión (V)')
    ax_v.set_yticks([-v_pico, 0, v_pico])
    ax_v.set_yticklabels([f'{-v_pico:.1f}', '0', f'{v_pico:.1f}'])
    ax_v.set_ylim(-1.25 * v_pico, 1.6 * v_pico)
    ax_v.legend(loc='upper center', ncol=3, fontsize=15)
    ax_p.set_ylabel('potencia (kW)')
    ax_p.set_yticks([p_min / 1e3, 0, 50, p_max / 1e3, 150])
    ax_p.set_yticklabels([f'{p_min / 1e3:.2f}', '0', '50', f'{p_max / 1e3:.2f}', '150'])
    ax_p.set_xlabel('t (ms)')
    ax_p.legend(loc='upper center', ncol=4, fontsize=15)
    ax_p.set_ylim(-30, 215)
    ax_v.set_title('Carga balanceada de 150 kW, fp 0.75, en 220/380 V, 50 Hz', fontsize=16, color=TEXTO)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-potencia-instantanea.png')


def neutro_cortado(destinos):
    """Corrimiento del neutro de la carga desbalanceada al cortarse el neutro."""
    admitancias = [1 / Z_A, 1 / Z_B, 1 / Z_C]
    fuentes = [V_AN, V_BN, V_CN]
    v_nn = sum(y * v for y, v in zip(admitancias, fuentes, strict=True)) / sum(admitancias)
    print(f'neutro cortado: VNn = {abs(v_nn):.2f} V a {math.degrees(cmath.phase(v_nn)):.2f}°')
    for nombre, v in zip('ABC', fuentes, strict=True):
        carga = v - v_nn
        print(f'  V{nombre}N = {abs(carga):.1f} V a {math.degrees(cmath.phase(carga)):.2f}°')

    fig, ax = plt.subplots(figsize=(8.5, 8.5))
    plano(ax, 300)
    puntas = dict(zip('abc', fuentes, strict=True))
    for inicio, fin in (('a', 'b'), ('b', 'c'), ('c', 'a')):
        ax.plot(
            [puntas[inicio].real, puntas[fin].real],
            [puntas[inicio].imag, puntas[fin].imag],
            color=TEXTO_2,
            lw=1,
            ls=':',
        )
    for nombre, v in puntas.items():
        flecha(ax, 0j, v, AZUL, ancho=2.2)
        desplazamiento = v / abs(v) * 22
        ax.text((v + desplazamiento).real, (v + desplazamiento).imag, nombre, color=TEXTO, ha='center', va='center')
    # Desplazamiento de cada rótulo para que no tape las flechas.
    rotulos = {'a': (0, 14), 'b': (28, -4), 'c': (8, 16)}
    for nombre, v in puntas.items():
        flecha(ax, v_nn, v, NARANJA, ancho=2.6)
        medio = (v_nn + v) / 2
        ax.text(
            medio.real + rotulos[nombre][0],
            medio.imag + rotulos[nombre][1],
            f'{abs(v - v_nn):.1f} V',
            color=NARANJA,
            fontsize=15,
        )
    flecha(ax, 0j, v_nn, AGUA, ancho=2.6)
    ax.plot([0], [0], 'o', color=AZUL, ms=8)
    ax.plot([v_nn.real], [v_nn.imag], 'o', color=NARANJA, ms=8)
    ax.text(-30, -28, 'n', color=AZUL)
    ax.text(v_nn.real + 10, v_nn.imag + 14, 'N', color=NARANJA)
    ax.text(v_nn.real / 2 - 105, v_nn.imag / 2 + 18, f'{abs(v_nn):.2f} V', color=AGUA, fontsize=15)
    ax.set_title('Neutro cortado: tensiones de fuente (azul) y de carga (naranja)', fontsize=15, color=TEXTO)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-neutro-cortado.png')


def componentes_simetricas(destinos):
    """Corrientes de la carga de cuatro hilos (con neutro) como suma de sus componentes simétricas."""
    corrientes = [V_AN / Z_A, V_BN / Z_B, V_CN / Z_C]
    i_a, i_b, i_c = corrientes
    i_0 = (i_a + i_b + i_c) / 3
    i_1 = (i_a + A * i_b + A**2 * i_c) / 3
    i_2 = (i_a + A**2 * i_b + A * i_c) / 3
    for nombre, i in (('0', i_0), ('1', i_1), ('2', i_2)):
        print(f'componentes: I{nombre} = {abs(i):.3f} A a {math.degrees(cmath.phase(i)):.2f}°')
    # Fase a: (1, 1, 1); fase b: (1, a², a); fase c: (1, a, a²).
    giros = {'a': (1, 1), 'b': (A**2, A), 'c': (A, A**2)}

    # Rótulo de cada corriente, puesto a mano para que no tape las puntas.
    rotulos = {'a': (18.5, -2.6), 'b': (-4.5, -11.0), 'c': (2.0, 17.3)}

    fig, ax = plt.subplots(figsize=(8.5, 8.5))
    plano(ax, 23, unidad='A')
    ax.set_xlim(-8, 24)
    ax.set_ylim(-14, 18)
    for (nombre, (giro_1, giro_2)), i in zip(giros.items(), corrientes, strict=True):
        flecha(ax, 0j, i, TEXTO, ancho=1.6, estilo='--', cabeza=18)
        punta_0 = i_0
        punta_1 = punta_0 + giro_1 * i_1
        punta_2 = punta_1 + giro_2 * i_2
        flecha(ax, 0j, punta_0, AGUA, ancho=3.2, cabeza=20)
        flecha(ax, punta_0, punta_1, AZUL, ancho=3.2, cabeza=20)
        flecha(ax, punta_1, punta_2, NARANJA, ancho=3.2, cabeza=14)
        ax.text(
            *rotulos[nombre],
            f'$\\mathbf{{I}}_{nombre}$ = {abs(i):.0f} A',
            color=TEXTO,
            ha='center',
            va='center',
            fontsize=16,
        )
    for color, rotulo in (
        (AGUA, f'$\\mathbf{{I}}_0$ = {abs(i_0):.2f} A'),
        (AZUL, f'$\\mathbf{{I}}_1$ = {abs(i_1):.2f} A'),
        (NARANJA, f'$\\mathbf{{I}}_2$ = {abs(i_2):.2f} A'),
    ):
        ax.plot([], [], color=color, lw=3.2, label=rotulo)
    ax.legend(loc='lower right', fontsize=15)
    ax.set_title(
        'Carga de cuatro hilos: cada corriente es $\\mathbf{I}_0 + \\mathbf{I}_1 + \\mathbf{I}_2$ (girados)',
        fontsize=16,
        color=TEXTO,
    )
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-componentes-simetricas.png')


def main():
    """Dibuja las cuatro gráficas en cada carpeta pasada como argumento."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    fasores_fase_linea(destinos)
    potencia_instantanea(destinos)
    neutro_cortado(destinos)
    componentes_simetricas(destinos)


if __name__ == '__main__':
    main()
