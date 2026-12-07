"""Gráficas del capítulo 16 a partir de las fórmulas de los apuntes.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap16.py slides/img/cap16 docs/apuntes/img/cap16
"""

import math
import pathlib
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import optimize, signal  # noqa: E402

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

OMEGA_RED = 2 * math.pi * 50

# Barra de 13.2 kV y banco de 6 Mvar de los capítulos 8 y 15 (datos supuestos).
V_M = math.sqrt(2) * 13_200 / math.sqrt(3)
L_RED = 13_200**2 / 250e6 / OMEGA_RED
R_RED = 13_200**2 / 250e6 / 10
C_BANCO = 6e6 / (OMEGA_RED * 13_200**2)

# Tramo de alimentador de 13.2 kV del ejemplo de la sección 16.5 (datos supuestos).
R_TRAMO = 0.30 * 8
L_TRAMO = 0.38 * 8 / OMEGA_RED
C_TRAMO = 1.2e6 / (OMEGA_RED * 13_200**2)
R_CARGA = 13_200**2 / 3e6
I_EXTRA, FI_EXTRA, T_EXTRA = 150.0, math.radians(60), 0.040

# Lazo simplificado de regulación de tensión de la sección 16.6 (datos supuestos).
TAU_A, TAU_E, TAU_G = 0.1, 0.4, 1.0

# Línea de 500 kV con compensación serie de la sección 16.6 (datos supuestos).
V_M_500 = math.sqrt(2) * 500_000 / math.sqrt(3)
R_LAZO = 0.028 * 400 + 0.5
X_LAZO = 0.32 * 400 + 80.0
X_SERIE = 0.5 * 0.32 * 400
L_LAZO = X_LAZO / OMEGA_RED
C_SERIE = 1 / (OMEGA_RED * X_SERIE)


def guardar(fig, destinos, nombre):
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def maximo(funcion, desde, hasta):
    """Máximo exacto (optimización acotada) de una función escalar en un intervalo."""
    resultado = optimize.minimize_scalar(
        lambda t: -funcion(t), bounds=(desde, hasta), method='bounded', options={'xatol': 1e-13}
    )
    return resultado.x, float(funcion(resultado.x))


def suma_residuos(num, den):
    """Función del tiempo (forma cerrada) que es la inversa de num/den por fracciones parciales."""
    residuos, polos, _ = signal.residue(num, den)

    def f(t):
        t = np.asarray(t, dtype=float)
        return sum((r * np.exp(p * t)).real for r, p in zip(residuos, polos, strict=True))

    return f


def superposicion(destinos):
    """Ejemplo 16.4 del libro: v1(t) y sus tres partes por superposición (ejemplo 16.5)."""
    den = np.polymul([1, 1], [1, 2])
    partes = [
        ([30], 'fuente de 10 V', AZUL),
        ([10], 'corriente inicial del inductor', AGUA),
        ([5, 0], 'tensión inicial del capacitor', NARANJA),
    ]
    total = suma_residuos([5, 40], den)
    t_p, v_p = maximo(total, 0.1, 2.0)
    print(f'superposición: pico de v1 {v_p:.4f} V en {t_p:.4f} s (ln(12/7) = {math.log(12 / 7):.4f} s)')
    t_seconds = np.linspace(0, 6, 2000)
    fig, ax = plt.subplots(figsize=(11, 6))
    for num, rotulo, color in partes:
        ax.plot(t_seconds, suma_residuos(num, den)(t_seconds), color=color, lw=2, ls='--', label=rotulo)
    ax.plot(t_seconds, total(t_seconds), color=TEXTO, lw=3, label='$v_1$, la suma')
    ax.plot([t_p], [v_p], 'o', color=TEXTO, ms=8)
    ax.annotate(
        f'{v_p:.2f} V en {t_p:.3f} s',
        xy=(t_p, v_p),
        xytext=(t_p + 0.5, v_p + 0.4),
        fontsize=16,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.axhline(0, color=TEXTO_2, lw=1)
    ax.set_xlabel('$t$ (s)')
    ax.set_ylabel('$v$ (V)')
    ax.set_xlim(0, 6)
    ax.set_ylim(-1, 12)
    ax.legend(loc='upper right', fontsize=15)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-superposicion.png')


def carga_atrapada(destinos):
    """Reconexión del banco con la fuente Vm cos(ωt) y tres tensiones iniciales del banco."""
    casos = [(0.0, 'banco descargado', AZUL), (-V_M, 'carga atrapada $-V_m$', NARANJA), (V_M, 'carga $+V_m$', AGUA)]
    den = np.polymul([1, 0, OMEGA_RED**2], [L_RED * C_BANCO, R_RED * C_BANCO, 1])
    t_seconds = np.linspace(0, 5e-3, 4000)
    fig, (ax_i, ax_v) = plt.subplots(2, 1, figsize=(10, 7.4), sharex=True)
    for v_0, rotulo, color in casos:
        # I(s) = [Vm s/(s² + ω²) − v0/s] / (R + sL + 1/(sC)); V_C(s) = I/(sC) + v0/s
        num_i = np.polymul([V_M - v_0, 0, -v_0 * OMEGA_RED**2], [C_BANCO])
        corriente = suma_residuos(num_i, den)
        # El término independiente de este numerador es −v0 ω² + v0 ω² = 0: el factor s se cancela con el de s·den.
        num_v = np.polyadd(np.array([V_M - v_0, 0, -v_0 * OMEGA_RED**2]), np.polymul([v_0], den))
        tension = suma_residuos(num_v[:-1], den)
        ax_i.plot(t_seconds * 1000, corriente(t_seconds) / 1000, color=color, lw=2.5, label=rotulo)
        ax_v.plot(t_seconds * 1000, tension(t_seconds) / 1000, color=color, lw=2.5)
        if v_0 <= 0:
            t_i, i_p = maximo(corriente, 0.5e-3, 1.0e-3)
            t_v, v_p = maximo(tension, 1.3e-3, 1.8e-3)
            print(
                f'carga atrapada v0 = {v_0:.1f} V: pico de i {i_p:.1f} A en {t_i * 1000:.4f} ms; '
                f'pico de v_C {v_p:.1f} V = {v_p / V_M:.4f} Vm en {t_v * 1000:.4f} ms'
            )
            ax_v.plot([t_v * 1000], [v_p / 1000], 'o', color=color, ms=8)
            ax_v.annotate(
                f'{v_p / 1000:.2f} kV',
                xy=(t_v * 1000, v_p / 1000),
                xytext=(t_v * 1000 + 0.35, v_p / 1000 + 1.5),
                fontsize=16,
                color=TEXTO,
                arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
            )
    ax_i.axhline(0, color=TEXTO_2, lw=1)
    ax_i.set_ylabel('$i$ (kA)')
    ax_i.set_ylim(-5.5, 8)
    ax_i.legend(loc='upper center', fontsize=15, ncol=3)
    ax_v.axhline(0, color=TEXTO_2, lw=1)
    ax_v.set_ylabel('$v_C$ (kV)')
    ax_v.set_ylim(-20, 37)
    ax_v.set_xlabel('$t$ (ms)')
    ax_v.set_xlim(0, 5)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-carga-atrapada.png')


def alimentador_estado(destinos):
    """Simulación del modelo de estado x' = Ax + Bu del tramo de alimentador con scipy.signal.lsim."""
    a = np.array([[-1 / (R_CARGA * C_TRAMO), 1 / C_TRAMO], [-1 / L_TRAMO, -R_TRAMO / L_TRAMO]])
    b = np.array([[0, -1 / C_TRAMO], [1 / L_TRAMO, 0]])
    sistema = signal.StateSpace(a, b, np.eye(2), np.zeros((2, 2)))
    t_seconds = np.arange(0, 0.1 + 1e-9, 2e-6)
    u = np.column_stack(
        [
            V_M * np.cos(OMEGA_RED * t_seconds),
            np.where(t_seconds >= T_EXTRA, I_EXTRA * np.cos(OMEGA_RED * t_seconds - FI_EXTRA), 0.0),
        ]
    )
    _, y, _ = signal.lsim(sistema, u, t_seconds, X0=[0, 0])
    # Picos de la energización en forma cerrada: V(s) = H11(s) Vm s/(s² + ω²), I(s) = H21(s) Vm s/(s² + ω²)
    num_h, den_h = signal.ss2tf(a, b, np.eye(2), np.zeros((2, 2)), input=0)
    den = np.polymul(den_h, [1, 0, OMEGA_RED**2])
    tension = suma_residuos(np.polymul(np.trim_zeros(num_h[0], 'f'), [V_M, 0]), den)
    corriente = suma_residuos(np.polymul(np.trim_zeros(num_h[1], 'f'), [V_M, 0]), den)
    t_v, v_p = maximo(tension, 1.0e-3, 2.0e-3)
    t_i, i_p = maximo(corriente, 0.4e-3, 1.2e-3)
    print(f'alimentador: autovalores de A {np.linalg.eigvals(a)}')
    print(f'alimentador: pico de v {v_p:.1f} V = {v_p / V_M:.4f} Vm en {t_v * 1000:.4f} ms')
    print(f'alimentador: pico de i {i_p:.2f} A en {t_i * 1000:.4f} ms')
    antes = t_seconds < T_EXTRA
    diferencia = np.max(np.abs(y[antes, 0] - tension(t_seconds[antes])))
    print(f'alimentador: lsim (paso de 2 µs) frente a la forma cerrada antes de 40 ms: {diferencia * 1000:.2f} mV')

    fig, (ax_v, ax_i) = plt.subplots(2, 1, figsize=(11, 7.4), sharex=True)
    ax_v.plot(t_seconds * 1000, y[:, 0] / 1000, color=AZUL, lw=2)
    ax_v.plot([t_v * 1000], [v_p / 1000], 'o', color=AZUL, ms=8)
    ax_v.annotate(
        f'{v_p / 1000:.2f} kV en {t_v * 1000:.2f} ms',
        xy=(t_v * 1000, v_p / 1000),
        xytext=(8, 14.5),
        fontsize=16,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_v.set_ylabel('$v$ (kV)')
    ax_v.set_ylim(-13, 17.5)
    ax_i.plot(t_seconds * 1000, y[:, 1], color=NARANJA, lw=2)
    ax_i.plot([t_i * 1000], [i_p], 'o', color=NARANJA, ms=8)
    ax_i.annotate(
        f'{i_p:.0f} A en {t_i * 1000:.2f} ms',
        xy=(t_i * 1000, i_p),
        xytext=(8, 470),
        fontsize=16,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_i.set_ylabel('$i$ (A)')
    ax_i.set_ylim(-420, 560)
    for ax in (ax_v, ax_i):
        ax.axhline(0, color=TEXTO_2, lw=1)
        ax.axvline(T_EXTRA * 1000, color=TEXTO_2, lw=1.2, ls='--')
    ax_v.text(T_EXTRA * 1000 + 1, 14.5, 'carga extra', fontsize=15, color=TEXTO_2)
    ax_i.set_xlabel('$t$ (ms)')
    ax_i.set_xlim(0, 100)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-alimentador-estado.png')


def polos_regulador(destinos):
    """Lugar de los polos del lazo de regulación al variar K, y respuesta al escalón para dos ganancias."""
    den_abierto = np.polymul(np.polymul([TAU_A, 1], [TAU_E, 1]), [TAU_G, 1])
    k_critico = den_abierto[1] * den_abierto[2] / den_abierto[0] - den_abierto[3]
    omega_cruce = math.sqrt(den_abierto[2] / den_abierto[0])
    print(f'regulador: K crítico {k_critico:.4f}, cruce en ±j{omega_cruce:.4f} rad/s')

    fig, (ax_p, ax_y) = plt.subplots(1, 2, figsize=(14, 5.8))
    ganancias = np.linspace(0, 30, 3001)
    lugar = np.array([np.sort_complex(np.roots(np.polyadd(den_abierto, [k]))) for k in ganancias])
    for rama in range(3):
        ax_p.plot(lugar[:, rama].real, lugar[:, rama].imag, color=TEXTO_2, lw=1.5)
        ax_p.plot(lugar[:, rama].real, -lugar[:, rama].imag, color=TEXTO_2, lw=1.5)
    for k, color in ((5, AGUA), (10, AZUL), (k_critico, TEXTO), (25, NARANJA)):
        polos = np.roots(np.polyadd(den_abierto, [k]))
        ax_p.plot(polos.real, polos.imag, 'x', color=color, ms=12, mew=3, label=f'$K = {k:g}$')
    polos_abiertos = np.roots(den_abierto)
    ax_p.plot(polos_abiertos.real, polos_abiertos.imag, 'o', mfc='white', mec=TEXTO, ms=9, mew=2, label='$K = 0$')
    ax_p.axvline(0, color=TEXTO, lw=1.2)
    ax_p.axhline(0, color=TEXTO_2, lw=1)
    ax_p.set_xlim(-16, 3)
    ax_p.set_ylim(-9, 9)
    ax_p.set_xlabel('$\\sigma$ (1/s)')
    ax_p.set_ylabel('$j\\omega$ (rad/s)')
    ax_p.legend(loc='lower left', fontsize=14, ncol=2)

    t_seconds = np.linspace(0, 6, 3000)
    for k, color in ((5, AGUA), (10, AZUL)):
        den = np.polyadd(den_abierto, [k])
        salida = suma_residuos([k], np.polymul(den, [1, 0]))
        t_p, y_p = maximo(salida, 0.3, 1.5)
        print(f'regulador K = {k}: pico {y_p:.5f} en {t_p:.4f} s; valor final {k / (1 + k):.5f}')
        ax_y.plot(t_seconds, salida(t_seconds), color=color, lw=2.5, label=f'$K = {k}$')
        ax_y.axhline(k / (1 + k), color=color, lw=1.2, ls='--')
        ax_y.plot([t_p], [y_p], 'o', color=color, ms=8)
        ax_y.annotate(f'{y_p:.3f}', xy=(t_p, y_p), xytext=(t_p + 0.4, y_p + 0.04), fontsize=15, color=TEXTO)
    ax_y.axhline(1, color=TEXTO_2, lw=1)
    ax_y.set_xlabel('$t$ (s)')
    ax_y.set_ylabel('$v_G$ (por unidad)')
    ax_y.set_xlim(0, 6)
    ax_y.set_ylim(0, 1.6)
    ax_y.legend(loc='lower right', fontsize=15)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-polos-regulador.png')


def compensacion_serie(destinos):
    """Polos de la línea compensada (y su corrimiento con una resistencia negativa) y la corriente de falla."""
    fig, (ax_p, ax_i) = plt.subplots(1, 2, figsize=(14, 5.8), gridspec_kw={'width_ratios': [1, 1.5]})
    for r_neg, color in ((0, AZUL), (5, AGUA), (10, TEXTO_2), (15, NARANJA)):
        polos = np.roots([L_LAZO, R_LAZO - r_neg, 1 / C_SERIE])
        ax_p.plot(polos.real, polos.imag, 'x', color=color, ms=12, mew=3, label=f'$R_n = {r_neg}$ Ω')
    ax_p.plot([0], [0], 'o', mfc='white', mec=TEXTO, ms=10, mew=2)
    ax_p.plot([0, 0], [OMEGA_RED, -OMEGA_RED], 's', mfc='white', mec=TEXTO_2, ms=9, mew=2, label='fuente, $\\pm j314$')
    ax_p.axvline(0, color=TEXTO, lw=1.2)
    ax_p.axhline(0, color=TEXTO_2, lw=1)
    ax_p.set_xlim(-12, 6)
    ax_p.set_ylim(-360, 360)
    ax_p.set_xlabel('$\\sigma$ (1/s)')
    ax_p.set_ylabel('$j\\omega$ (rad/s)')
    ax_p.legend(loc='center left', fontsize=13, bbox_to_anchor=(0.0, 0.5))

    # Falla en el cruce por cero: I(s) = Vm ω s / [(s² + ω²)(L s² + R s + 1/C)]
    den = np.polymul([1, 0, OMEGA_RED**2], [L_LAZO, R_LAZO, 1 / C_SERIE])
    con_serie = suma_residuos([V_M_500 * OMEGA_RED, 0], den)
    sin_serie = suma_residuos([V_M_500 * OMEGA_RED], np.polymul([1, 0, OMEGA_RED**2], [L_LAZO, R_LAZO]))
    t_c, i_c = maximo(lambda t: -con_serie(t), 0.015, 0.024)
    t_s, i_s = maximo(sin_serie, 0.005, 0.014)
    print(f'compensación serie: |i| máximo {i_c:.1f} A en {t_c * 1000:.4f} ms')
    print(f'sin compensación: pico {i_s:.1f} A en {t_s * 1000:.4f} ms')
    t_seconds = np.linspace(0, 0.3, 6000)
    ax_i.plot(t_seconds * 1000, sin_serie(t_seconds) / 1000, color=TEXTO_2, lw=1.8, label='sin compensación')
    ax_i.plot(t_seconds * 1000, con_serie(t_seconds) / 1000, color=AZUL, lw=2, label='compensación 50 %')
    ax_i.plot([t_c * 1000], [-i_c / 1000], 'o', color=AZUL, ms=8)
    ax_i.annotate(
        f'{-i_c / 1000:.2f} kA en {t_c * 1000:.1f} ms',
        xy=(t_c * 1000, -i_c / 1000),
        xytext=(45, -5.9),
        fontsize=15,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_i.axhline(0, color=TEXTO_2, lw=1)
    ax_i.set_xlabel('$t$ (ms)')
    ax_i.set_ylabel('$i$ (kA)')
    ax_i.set_xlim(0, 300)
    ax_i.set_ylim(-6.3, 6.3)
    ax_i.legend(loc='upper right', fontsize=14, ncol=2)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-compensacion-serie.png')


def main():
    """Genera las cinco gráficas en cada carpeta indicada en la línea de comandos."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    superposicion(destinos)
    carga_atrapada(destinos)
    alimentador_estado(destinos)
    polos_regulador(destinos)
    compensacion_serie(destinos)


if __name__ == '__main__':
    main()
