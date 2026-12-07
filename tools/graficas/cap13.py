"""Gráficas del capítulo 13 a partir de los valores de los apuntes.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap13.py slides/img/cap13 docs/apuntes/img/cap13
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


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def corrientes_ejemplo_13_3():
    """Fasores de las corrientes de lazo del ejemplo 13.3 (amplitudes, A)."""
    z_l1 = complex(R_3, OMEGA_3 * L1_3)
    z_m = complex(0, OMEGA_3 * M_3)
    z_l2 = complex(0, OMEGA_3 * L2_3 - 1 / (OMEGA_3 * C_3))
    matriz = np.array([[z_l1, z_m], [z_m, z_l2]])
    i1, i2 = np.linalg.solve(matriz, np.array([V_3, 0]))
    return complex(i1), complex(i2)


def energia(destinos):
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


def ahorro_autotransformador(destinos):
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


def flecha(ax, z, color, etiqueta, desplazamiento, lw=3.0):
    """Dibuja un fasor desde el origen con su rótulo."""
    ax.annotate(
        '',
        xy=(z.real, z.imag),
        xytext=(0, 0),
        arrowprops={'arrowstyle': '-|>', 'color': color, 'lw': lw, 'mutation_scale': 22},
    )
    ax.text(z.real + desplazamiento[0], z.imag + desplazamiento[1], etiqueta, color=color, fontsize=19)


def desfase_yd(destinos):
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


def corriente_circulante(destinos):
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


def main():
    """Dibuja las gráficas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    energia(destinos)
    ahorro_autotransformador(destinos)
    desfase_yd(destinos)
    corriente_circulante(destinos)


if __name__ == '__main__':
    main()
