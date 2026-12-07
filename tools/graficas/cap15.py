"""Gráficas del capítulo 15 a partir de las fórmulas de los apuntes.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap15.py slides/img/cap15 docs/apuntes/img/cap15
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

# Red de 13.2 kV, 50 Hz, de los ejemplos originales de los capítulos 7 y 8 (datos supuestos).
V_M = math.sqrt(2) * 13_200 / math.sqrt(3)
OMEGA_RED = 2 * math.pi * 50
L_RED = 13_200**2 / 250e6 / OMEGA_RED
R_RED = 13_200**2 / 250e6 / 10
C_BANCO = 6e6 / (OMEGA_RED * 13_200**2)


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


def valor_final(destinos):
    """Corriente del inductor del filtro LC (1 mH, 2 mF) ante 100 A: con R_d el TVF vale; sin R_d, no."""
    omega_0 = 1 / math.sqrt(1e-3 * 2e-3)

    def con_rd(t):
        return 100 - 100 * np.exp(-500 * t) * (np.cos(500 * t) + np.sin(500 * t))

    def sin_rd(t):
        return 100 * (1 - np.cos(omega_0 * t))

    t_max, i_max = maximo(con_rd, 4e-3, 9e-3)
    print(f'valor final: con Rd, máximo {i_max:.3f} A en {t_max * 1000:.3f} ms; sin Rd, oscila entre 0 y 200 A')

    t_seconds = np.linspace(0, 20e-3, 4000)
    t_ms = t_seconds * 1000
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.plot(t_ms, sin_rd(t_seconds), color=NARANJA, lw=2.2, label='sin $R_d$: polos en $\\pm j\\omega_0$')
    ax.plot(t_ms, con_rd(t_seconds), color=AZUL, lw=3, label='con $R_d = 0.5\\ \\Omega$')
    ax.axhline(100, color=TEXTO, lw=1.4, ls='--', label='$\\lim_{s \\to 0} sI_L(s) = 100$ A')
    ax.set_xlabel('$t$ (ms)')
    ax.set_ylabel('$i_L$ (A)')
    ax.set_xlim(0, 20)
    ax.set_ylim(-5, 275)
    ax.legend(loc='upper left', fontsize=15, ncol=3)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-valor-final.png')


def banco_dos_pares(destinos):
    """Conexión del banco con la fuente Vm cos(ωt): los dos pares de polos de I(s), por fracciones parciales."""
    num = [C_BANCO * V_M, 0, 0]
    den = np.polymul([1, 0, OMEGA_RED**2], [L_RED * C_BANCO, R_RED * C_BANCO, 1])
    residuos, polos, _ = signal.residue(num, den)

    def termino(t, condicion):
        t = np.asarray(t, dtype=float)
        return sum((r * np.exp(p * t)).real for r, p in zip(residuos, polos, strict=True) if condicion(p))

    def red(t):
        return termino(t, lambda p: abs(p.real) < 1e-6)

    def transitorio(t):
        return termino(t, lambda p: abs(p.real) >= 1e-6)

    def total(t):
        return red(t) + transitorio(t)

    t_pico, i_pico = maximo(total, 0.5e-3, 1.0e-3)
    print(f'banco con fuente coseno: primer pico {i_pico:.1f} A en {t_pico * 1000:.4f} ms')
    for r, p in zip(residuos, polos, strict=True):
        if p.imag > 0:
            print(f'  polo {p.real:.3f} + j{p.imag:.2f}: 2|K| = {2 * abs(r):.2f} A')

    t_seconds = np.linspace(0, 10e-3, 5000)
    t_ms = t_seconds * 1000
    fig, (ax_t, ax_c) = plt.subplots(2, 1, figsize=(10, 6.6), sharex=True)
    ax_t.plot(t_ms, total(t_seconds) / 1000, color=NARANJA, lw=2.5)
    ax_t.plot([t_pico * 1000], [i_pico / 1000], 'o', color=NARANJA, ms=8)
    ax_t.annotate(
        f'{i_pico / 1000:.2f} kA en {t_pico * 1000:.2f} ms',
        xy=(t_pico * 1000, i_pico / 1000),
        xytext=(1.6, 2.55),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_t.axhline(0, color=TEXTO_2, lw=1)
    ax_t.set_ylabel('$i$ (kA)')
    ax_t.set_ylim(-3.2, 3.4)
    ax_t.set_title('corriente total', fontsize=18, color=TEXTO, loc='left')

    ax_c.plot(t_ms, transitorio(t_seconds) / 1000, color=AZUL, lw=2, label='polos $-15.7 \\pm j2028$ (323 Hz)')
    ax_c.plot(t_ms, red(t_seconds) / 1000, color=AGUA, lw=3, label='polos $\\pm j314$ (50 Hz)')
    ax_c.axhline(0, color=TEXTO_2, lw=1)
    ax_c.set_ylabel('$i$ (kA)')
    ax_c.set_ylim(-3.2, 4.6)
    ax_c.set_xlabel('$t$ (ms)')
    ax_c.set_xlim(0, 10)
    ax_c.legend(loc='upper right', fontsize=15, ncol=2)
    ax_c.set_title('un término por cada par de polos', fontsize=18, color=TEXTO, loc='left')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-banco-dos-pares.png')


def ttr_convolucion(destinos):
    """TTR como convolución de la respuesta al impulso z(t) de la barra con la rampa de corriente inyectada."""
    capacidad, resistencia = 20e-9, 1000.0
    alpha = 1 / (2 * resistencia * capacidad)
    omega_0 = 1 / math.sqrt(L_RED * capacidad)
    omega_d = math.sqrt(omega_0**2 - alpha**2)
    pendiente = V_M / L_RED

    def z_de_t(t):
        return np.exp(-alpha * t) * (np.cos(omega_d * t) - alpha / omega_d * np.sin(omega_d * t)) / capacidad

    def ttr(t):
        return V_M * (1 - np.exp(-alpha * t) * (np.cos(omega_d * t) + alpha / omega_d * np.sin(omega_d * t)))

    t_pico = math.pi / omega_d
    v_pico = float(ttr(t_pico))
    print(f'TTR: pico {v_pico:.1f} V = {v_pico / V_M:.4f} Vm en {t_pico * 1e6:.3f} µs')

    fig, (ax_z, ax_v) = plt.subplots(1, 2, figsize=(13, 5.2))
    lam = np.linspace(0, t_pico, 1500)
    z_ohm_us = z_de_t(lam) * 1e-6  # Ω/µs
    rampa = pendiente * (t_pico - lam)  # A, invertida y desplazada
    ax_z.plot(lam * 1e6, z_ohm_us, color=AZUL, lw=2.5, label='$z(\\lambda)$ (Ω/µs)')
    ax_z.plot(lam * 1e6, rampa, color=NARANJA, lw=2.5, label='$S\\,(t - \\lambda)$ (A)')
    producto = z_ohm_us * rampa
    ax_z.fill_between(lam * 1e6, 0, producto / 100, color=AGUA, alpha=0.35, lw=0, label='producto (escala 1/100)')
    ax_z.axhline(0, color=TEXTO_2, lw=1)
    ax_z.set_xlabel('$\\lambda$ (µs)')
    ax_z.set_title(f'$t = {t_pico * 1e6:.1f}$ µs', fontsize=18, color=TEXTO, loc='left')
    ax_z.set_xlim(0, t_pico * 1e6)
    ax_z.set_ylim(-65, 110)
    ax_z.legend(loc='upper right', fontsize=14)

    t_seconds = np.linspace(0, 100e-6, 3000)
    ax_v.plot(t_seconds * 1e6, ttr(t_seconds) / 1000, color=AZUL, lw=2.8)
    ax_v.axhline(V_M / 1000, color=TEXTO_2, lw=1.2, ls='--', label='$V_m$ = 10.78 kV')
    ax_v.legend(loc='lower right', fontsize=16)
    ax_v.plot([t_pico * 1e6], [v_pico / 1000], 'o', color=AZUL, ms=8)
    ax_v.annotate(
        f'{v_pico / 1000:.2f} kV en {t_pico * 1e6:.1f} µs',
        xy=(t_pico * 1e6, v_pico / 1000),
        xytext=(32, 18.2),
        fontsize=17,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_v.set_xlabel('$t$ (µs)')
    ax_v.set_ylabel('$v(t) = z * i_{\\mathrm{iny}}$ (kV)')
    ax_v.set_xlim(0, 100)
    ax_v.set_ylim(0, 20)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-ttr-convolucion.png')


def cortocircuito_angulo(destinos):
    """Cortocircuito RL con fuente Vm sen(ωt + α): la cd es el residuo k = Im sen(θ − α) del polo −R/L."""
    tau_seconds = 0.045
    modulo_z = 13_200 / math.sqrt(3) / 10_000
    theta = math.atan(OMEGA_RED * tau_seconds)
    resistencia = modulo_z * math.cos(theta)
    inductancia = modulo_z * math.sin(theta) / OMEGA_RED
    i_m = V_M / modulo_z

    def residuo_cd(alpha):
        return i_m * math.sin(theta - alpha)

    def corriente(t, alpha):
        return i_m * (np.sin(OMEGA_RED * t + alpha - theta) + math.sin(theta - alpha) * np.exp(-t / tau_seconds))

    # Control: el residuo del polo −R/L es la transformada de la fuente evaluada en ese polo, dividida por L.
    a = resistencia / inductancia
    for grados in (0, 30):
        alpha = math.radians(grados)
        v_en_polo = V_M * (-a * math.sin(alpha) + OMEGA_RED * math.cos(alpha)) / (a**2 + OMEGA_RED**2)
        print(
            f'cortocircuito: alfa = {grados}°, k = {residuo_cd(alpha):.1f} A'
            f' (V(-a)/L = {v_en_polo / inductancia:.1f} A)'
        )
    print(f'cortocircuito: Im = {i_m:.1f} A, theta = {math.degrees(theta):.3f}°')

    t_pico, i_pico = maximo(lambda t: corriente(t, 0.0), 5e-3, 15e-3)
    print(f'cortocircuito: alfa = 0, pico {i_pico:.1f} A en {t_pico * 1000:.3f} ms (kappa {i_pico / i_m:.4f})')

    t_seconds = np.linspace(0, 100e-3, 6000)
    t_ms = t_seconds * 1000
    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.plot(t_ms, corriente(t_seconds, theta) / 1000, color=AGUA, lw=2.2, label='$\\alpha = \\theta$: $k = 0$')
    ax.plot(t_ms, corriente(t_seconds, 0.0) / 1000, color=AZUL, lw=2.6, label='$\\alpha = 0$')
    ax.plot(
        t_ms,
        residuo_cd(0.0) * np.exp(-t_seconds / tau_seconds) / 1000,
        color=NARANJA,
        lw=2.2,
        ls='--',
        label='$k\\,e^{-t/\\tau}$, $\\alpha = 0$',
    )
    ax.plot([t_pico * 1000], [i_pico / 1000], 'o', color=AZUL, ms=8)
    ax.annotate(
        f'{i_pico / 1000:.2f} kA en {t_pico * 1000:.2f} ms',
        xy=(t_pico * 1000, i_pico / 1000),
        xytext=(20, 26),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.axhline(0, color=TEXTO_2, lw=1)
    ax.set_xlabel('$t$ (ms)')
    ax.set_ylabel('$i$ (kA)')
    ax.set_xlim(0, 100)
    ax.set_ylim(-17, 36)
    ax.legend(loc='upper right', fontsize=15)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-cortocircuito-angulo.png')


def main():
    """Genera las cuatro gráficas en cada carpeta indicada en la línea de comandos."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    valor_final(destinos)
    banco_dos_pares(destinos)
    ttr_convolucion(destinos)
    cortocircuito_angulo(destinos)


if __name__ == '__main__':
    main()
