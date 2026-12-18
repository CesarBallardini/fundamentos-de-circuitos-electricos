"""Gráficas y esquemas propios del capítulo 15.

Gráficas (matplotlib, a partir de las fórmulas de los apuntes): valor final, banco con dos pares de polos, TTR como
convolución y cortocircuito según el ángulo de la falla.
Esquemas (schemdraw, estilo común de esquemas.py): los circuitos de los cuatro ejemplos originales (filtro LC,
conexión del banco, TTR con la red real y con la corriente inyectada, cortocircuito).

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap15.py slides/img/cap15 docs/apuntes/img/cap15
"""

import math
import pathlib
import sys
from typing import TYPE_CHECKING, overload

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy import optimize, signal  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
# Se importa como módulo porque este script ya define sus propios colores y su guardar() para las gráficas.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esquemas  # noqa: E402
from esquemas import elm, nodo_suelto, secundario  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

    from matplotlib.figure import Figure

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


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def maximo(funcion: Callable[[float], float], desde: float, hasta: float) -> tuple[float, float]:
    """Máximo exacto (optimización acotada) de una función escalar en un intervalo."""
    resultado = optimize.minimize_scalar(
        lambda t: -funcion(t), bounds=(desde, hasta), method='bounded', options={'xatol': 1e-13}
    )
    # minimize_scalar admite métodos propios que devuelven cualquier objeto; con 'bounded' es un OptimizeResult.
    if not isinstance(resultado, optimize.OptimizeResult):
        raise TypeError(f'minimize_scalar devolvió {type(resultado).__name__}, no un OptimizeResult')
    return resultado.x, float(funcion(resultado.x))


def valor_final(destinos: list[pathlib.Path]) -> None:
    """Corriente del inductor del filtro LC (1 mH, 2 mF) ante 100 A: con R_d el TVF vale; sin R_d, no."""
    omega_0 = 1 / math.sqrt(1e-3 * 2e-3)

    @overload
    def con_rd(t: float) -> float: ...
    @overload
    def con_rd(t: np.ndarray) -> np.ndarray: ...
    def con_rd(t: float | np.ndarray) -> float | np.ndarray:
        return 100 - 100 * np.exp(-500 * t) * (np.cos(500 * t) + np.sin(500 * t))

    def sin_rd(t: np.ndarray) -> np.ndarray:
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


def banco_dos_pares(destinos: list[pathlib.Path]) -> None:
    """Conexión del banco con la fuente Vm cos(ωt): los dos pares de polos de I(s), por fracciones parciales."""
    num = [C_BANCO * V_M, 0, 0]
    den = np.polymul([1, 0, OMEGA_RED**2], [L_RED * C_BANCO, R_RED * C_BANCO, 1])
    residuos, polos, _ = signal.residue(num, den)

    def termino(t: float | np.ndarray, condicion: Callable[[complex], bool]) -> float | np.ndarray:
        t = np.asarray(t, dtype=float)
        return sum((r * np.exp(p * t)).real for r, p in zip(residuos, polos, strict=True) if condicion(p))

    def red(t: float | np.ndarray) -> float | np.ndarray:
        return termino(t, lambda p: abs(p.real) < 1e-6)

    def transitorio(t: float | np.ndarray) -> float | np.ndarray:
        return termino(t, lambda p: abs(p.real) >= 1e-6)

    @overload
    def total(t: float) -> float: ...
    @overload
    def total(t: np.ndarray) -> np.ndarray: ...
    def total(t: float | np.ndarray) -> float | np.ndarray:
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


def ttr_convolucion(destinos: list[pathlib.Path]) -> None:
    """TTR como convolución de la respuesta al impulso z(t) de la barra con la rampa de corriente inyectada."""
    capacidad, resistencia = 20e-9, 1000.0
    alpha = 1 / (2 * resistencia * capacidad)
    omega_0 = 1 / math.sqrt(L_RED * capacidad)
    omega_d = math.sqrt(omega_0**2 - alpha**2)
    pendiente = V_M / L_RED

    def z_de_t(t: np.ndarray) -> np.ndarray:
        return np.exp(-alpha * t) * (np.cos(omega_d * t) - alpha / omega_d * np.sin(omega_d * t)) / capacidad

    def ttr(t: float | np.ndarray) -> float | np.ndarray:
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


def cortocircuito_angulo(destinos: list[pathlib.Path]) -> None:
    """Cortocircuito RL con fuente Vm sen(ωt + α): la cd es el residuo k = Im sen(θ − α) del polo −R/L."""
    tau_seconds = 0.045
    modulo_z = 13_200 / math.sqrt(3) / 10_000
    theta = math.atan(OMEGA_RED * tau_seconds)
    resistencia = modulo_z * math.cos(theta)
    inductancia = modulo_z * math.sin(theta) / OMEGA_RED
    i_m = V_M / modulo_z

    def residuo_cd(alpha: float) -> float:
        return i_m * math.sin(theta - alpha)

    @overload
    def corriente(t: float, alpha: float) -> float: ...
    @overload
    def corriente(t: np.ndarray, alpha: float) -> np.ndarray: ...
    def corriente(t: float | np.ndarray, alpha: float) -> float | np.ndarray:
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


def esquema_filtro_lc(destinos: list[pathlib.Path]) -> None:
    """Ejemplo A: bus de 800 V, L con R_d en paralelo, C y la carga de 100 A (fuente de corriente)."""
    xa, xs, xo, xc = 0, 3, 11, 15
    alto, arriba = 4.5, 7
    with esquemas.dibujo() as d:
        elm.Line().right().at((xa, 0)).tox(xc)
        elm.Ground().at((6, 0))

        # Bus de 800 V con el + arriba, hasta el nodo s.
        elm.Line().up().at((xa, 0)).length(0.75)
        elm.SourceV().up().label('800 V', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().tox(xs)

        # Paralelo de L (arriba) y R_d (abajo) entre s y o; v es la caída sobre el paralelo.
        elm.Line().right().at((xs, alto)).length((xo - xs - 3) / 2)
        elm.Resistor().right().label('$R_d = 0.5$ Ω').label(('+', '$v$', '−'), loc='bot', color=AZUL)
        elm.Line().right().tox(xo)
        elm.Line().up().at((xs, alto)).toy(arriba)
        elm.Line().right().length((xo - xs - 3) / 2)
        elm.Inductor().right().label('$L = 1$ mH')
        elm.Line().right().tox(xo)
        elm.Line().down().toy(alto)
        esquemas.corriente(d, (xs + 0.1, arriba), 'right', '$i_L$')

        # Capacitor (v_o con el + arriba) y la carga, que toma 100 A desde t = 0.
        elm.Line().down().at((xo, alto)).length(0.75)
        elm.Capacitor().down().label('$C = 2$ mF', loc='bot').label(('+', '$v_o$', '−'), loc='top', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().right().at((xo, alto)).tox(xc)
        elm.Line().down().length(0.75)
        elm.SourceI().down().label('$100\\,u(t)$ A', loc='bot')
        elm.Line().down().toy(0)

        nodo_suelto(xs, alto, '$s$', ofst=(-0.45, 0.5))
        nodo_suelto(xo, alto, '$o$', ofst=(0.45, 0.5))
        secundario(xa, -1.3, 'bus de cd')
        secundario(xc, -1.3, 'convertidor (carga)')
    esquemas.guardar(d, destinos, 'esquema-filtro-lc')


def esquema_conexion_banco(destinos: list[pathlib.Path]) -> None:
    """Ejemplo B: la red como fuente v_s detrás de R_s y L_s, y el banco descargado que se conecta en t = 0."""
    x0, x1, alto = 0, 18, 4.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((x0, 0)).tox(x1)
        elm.Ground().at(((x0 + x1) / 2, 0))

        # Red: fuente v_s con el + arriba, y su impedancia de cortocircuito.
        elm.Line().up().at((x0, 0)).length(0.75)
        elm.SourceSin().up().label('$v_s$', loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(alto)
        elm.Line().right().length(2.5)
        elm.Resistor().right().label('$R_s = 0.0697$ Ω')
        elm.Line().right().length(2)
        elm.Inductor().right().label('$L_s = 2.2185$ mH')
        elm.Line().right().length(0.5)
        elm.Switch(action='close').right().label('$t = 0$')
        elm.Line().right().tox(x1)

        # Banco descargado, con el + arriba.
        elm.Line().down().length(0.75)
        elm.Capacitor().down().label('$C = 109.61$ µF', loc='bot').label(('+', '$v_C$', '−'), loc='top', color=AZUL)
        elm.Line().down().toy(0)

        esquemas.corriente(d, (x0 + 0.3, alto), 'right')
        secundario(x0 + 2.2, -1.0, 'a) $v_s = V_m$ (escalón)')
        secundario(x0 + 2.2, -1.6, 'b) $v_s = V_m \\cos \\omega t$')
        secundario(x1, -1.3, 'banco: $v_C(0) = 0$')
    esquemas.guardar(d, destinos, 'esquema-conexion-banco')


def esquema_ttr_red(destinos: list[pathlib.Path]) -> None:
    """Ejemplo C, la red real: fuente V_m cos ωt, L_s, C y R en la barra, y el interruptor que abre la falla."""
    xa, xb, xr, xf = 0, 9, 13.5, 20
    alto = 4.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((xa, 0)).tox(xf)
        elm.Ground().at(((xa + xb) / 2, 0))

        # Red: fuente senoidal con el + arriba y su inductancia, hasta la barra.
        elm.Line().up().at((xa, 0)).length(0.75)
        elm.SourceSin().up().label('$V_m \\cos \\omega t$', loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(alto)
        elm.Line().right().length(1.5)
        elm.Inductor().right().label('$L_s = 2.2185$ mH')
        elm.Line().right().tox(xb)

        # Capacidad y amortiguamiento de la barra, a tierra.
        elm.Line().down().at((xb, alto)).length(0.75)
        elm.Capacitor().down().label('$C = 20$ nF', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().right().at((xb, alto)).tox(xr)
        elm.Line().down().length(0.75)
        elm.Resistor().down().label('$R = 1000$ Ω', loc='bot')
        elm.Line().down().toy(0)

        # Interruptor que abre en t = 0, con la TTR entre sus contactos, y la falla franca en sus bornes.
        elm.Line().right().at((xr, alto)).length(0.75)
        elm.Switch(action='open').right().label('$t = 0$', loc='bot').label(('+', '$v$', '−'), loc='top', color=AZUL)
        elm.Line().right().tox(xf)
        elm.Line().down().toy(0)
        esquemas.corriente(d, (xf - 1.9, alto), 'right', '$i_f$')

        nodo_suelto(xb, alto, 'barra')
        secundario(xa, -1.3, 'red de 13.2 kV')
        secundario(xf + 0.9, alto / 2, 'falla')
    esquemas.guardar(d, destinos, 'esquema-ttr-red')


def esquema_ttr_inyeccion(destinos: list[pathlib.Path]) -> None:
    """Ejemplo C, estado 2: fuente apagada; L_s, C y R en paralelo, y la corriente inyectada en los bornes."""
    xl, xc, xr, xi = 0, 4.5, 9.5, 15
    alto = 4.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((xl, 0)).tox(xi)
        elm.Ground().at(((xc + xr) / 2, 0))
        elm.Line().right().at((xl, alto)).tox(xi)

        # La red con la fuente en cortocircuito: queda L_s de la barra a tierra.
        elm.Line().down().at((xl, alto)).length(0.75)
        elm.Inductor().down().label('$L_s = 2.2185$ mH', loc='top')
        elm.Line().down().toy(0)
        elm.Line().down().at((xc, alto)).length(0.75)
        elm.Capacitor().down().label('$C = 20$ nF', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().down().at((xr, alto)).length(0.75)
        elm.Resistor().down().label('$R = 1000$ Ω', loc='bot')
        elm.Line().down().toy(0)

        # La corriente inyectada en los bornes del interruptor, hacia la barra, y la tensión que produce.
        elm.Line().down().at((xi, alto)).length(0.75)
        elm.SourceI().down().reverse().label('$i_{\\mathrm{iny}}$', loc='bot').label(
            ('+', '$v$', '−'), loc='top', color=AZUL
        )
        elm.Line().down().toy(0)

        nodo_suelto(xr + 2.5, alto, 'bornes')
        secundario(xl, -1.3, 'fuente apagada')
        secundario((xl + xr) / 2, alto + 1.5, '$Z(s)$ vista desde los bornes')
        secundario(xi, -1.3, 'rampa $S\\,t$')
    esquemas.guardar(d, destinos, 'esquema-ttr-inyeccion')


def esquema_cortocircuito(destinos: list[pathlib.Path]) -> None:
    """Ejemplo D: la red vista desde la falla, fuente V_m sen(ωt + α) con R y L en serie, y la falla en t = 0."""
    alto, xf = 6, 14
    with esquemas.dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        elm.SourceSin().up().label('$V_m$ sen$(\\omega t + \\alpha)$', loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(alto)
        elm.Line().right().length(1)
        elm.Resistor().right().label('$R = 0.05377$ Ω')
        elm.Line().right().length(2.5)
        elm.Inductor().right().label('$L = 2.4198$ mH')
        elm.Line().right().tox(xf)
        esquemas.corriente(d, (xf - 2.0, alto), 'right')
        secundario(7.0, alto - 1.0, 'red vista desde la barra')
        secundario(7.0, alto - 1.6, '13.2 kV, 50 Hz, $\\tau = L/R = 45$ ms')
        nodo_suelto(xf, alto, 'barra')
        elm.Line().down().at((xf, alto)).length(1.5)
        elm.Switch(action='close').down().label('$t = 0$', loc='bot')
        elm.Line().down().toy(0)
        secundario(xf + 1.1, alto / 2 - 0.9, 'falla')
        elm.Line().left().tox(0)
        secundario(7.0, 1.0, '$i(0) = 0$')
    esquemas.guardar(d, destinos, 'esquema-cortocircuito')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_filtro_lc(destinos)
        esquema_conexion_banco(destinos)
        esquema_ttr_red(destinos)
        esquema_ttr_inyeccion(destinos)
        esquema_cortocircuito(destinos)


def main() -> None:
    """Genera las cuatro gráficas y los cinco esquemas en cada carpeta indicada en la línea de comandos."""
    destinos = [pathlib.Path(carpeta) for carpeta in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    valor_final(destinos)
    banco_dos_pares(destinos)
    ttr_convolucion(destinos)
    cortocircuito_angulo(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
