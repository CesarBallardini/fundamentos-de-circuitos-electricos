"""Gráficas y esquemas propios del capítulo 11.

Gráficas (matplotlib, a partir de los valores de los apuntes): potencia instantánea, armónicos, corrección del fp,
flujo entre dos barras y balance del alimentador.
Esquemas (schemdraw, estilo común de esquemas.py): los ejemplos 11.2, 11.9 y 11.15 del libro, que no tienen figura, y
los circuitos de los ejemplos originales (dos barras, alimentador con dos cargas y banco de capacitores de una planta).

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap11.py slides/img/cap11 docs/apuntes/img/cap11
"""

import math
import pathlib
import sys
from typing import TYPE_CHECKING, cast

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esquemas  # noqa: E402
from esquemas import NOTA, elm, nodo, secundario  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

    import numpy.typing as npt
    from matplotlib.axes import Axes
    from matplotlib.figure import Figure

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

# Ejemplo 11.1 del libro (valores de pico).
OMEGA_1 = 377.0
V_M, THETA_V = 120.0, math.radians(45)
I_M, THETA_I = 10.0, math.radians(-10)

# Ejemplo original de la corriente con armónicos (valores eficaces, 50 Hz).
OMEGA_RED = 2 * math.pi * 50
ARMONICAS = {1: (100.0, -20.0), 3: (30.0, 40.0), 5: (20.0, -70.0), 7: (10.0, 15.0)}

# Ejemplo original del banco de capacitores (trifásico, tensión de la planta fija).
P_PLANTA = 3.0e6
FP_INICIAL = 0.78
FP_FINAL = 0.95
V_FASE = 13.2e3 / math.sqrt(3)
R_ALIMENTADOR = 1.5

# Ejemplo original de la línea entre dos barras (tensiones entre fases en kV, impedancia por fase en ohms).
V_A_KV = 132.0
V_B_KV = 105.2 / math.sqrt(2) * math.sqrt(3)
DELTA_GRADOS = 12.0
R_LINEA, X_LINEA = 9.6, 32.0

# Ejemplo original del alimentador de 13.2 kV (impedancias por fase en ohms).
Z_TRAMO_1, Z_TRAMO_2 = 1.2 + 2.4j, 0.9 + 1.8j
Z_CARGA_B, Z_CARGA_C, Z_BANCO = 60 + 30j, 80 + 40j, -250j


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def biseccion(funcion: Callable[[float], float], inferior: float, superior: float) -> float:
    """Raíz de una función continua que cambia de signo entre los dos extremos."""
    f_inferior = funcion(inferior)
    for _ in range(80):
        medio = (inferior + superior) / 2
        f_medio = funcion(medio)
        if (f_medio > 0) == (f_inferior > 0):
            inferior, f_inferior = medio, f_medio
        else:
            superior = medio
    return (inferior + superior) / 2


def potencia_instantanea(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 11.1: v(t), i(t) y p(t) con su promedio, durante un período de la tensión."""
    periodo_ms = 2 * math.pi / OMEGA_1 * 1000
    promedio = 0.5 * V_M * I_M * math.cos(THETA_V - THETA_I)
    oscilacion = 0.5 * V_M * I_M
    # Extremos exactos: 2ωt + θv + θi = 2π (máximo) o 3π (mínimo).
    suma = THETA_V + THETA_I
    t_max_ms = (2 * math.pi - suma) / (2 * OMEGA_1) * 1000
    t_min_ms = (math.pi - suma) / (2 * OMEGA_1) * 1000
    # p < 0 cuando cos(2ωt + θv + θi) < -P/oscilación: un arco de 2(π - acos(P/oscilación)) por ciclo.
    fraccion_negativa = 1 - math.acos(-promedio / oscilacion) / math.pi
    print(
        f'potencia instantánea: P = {promedio:.1f} W, máximo {promedio + oscilacion:.1f} W en {t_max_ms:.3f} ms, '
        f'mínimo {promedio - oscilacion:.1f} W en {t_min_ms:.3f} ms, '
        f'p < 0 el {100 * fraccion_negativa:.1f} % del tiempo'
    )

    t_ms = np.linspace(0, periodo_ms, 2000)
    t_s = t_ms / 1000
    v = V_M * np.cos(OMEGA_1 * t_s + THETA_V)
    i = I_M * np.cos(OMEGA_1 * t_s + THETA_I)
    p = v * i

    fig, (ax_vi, ax_p) = plt.subplots(2, 1, figsize=(11, 8.4), sharex=True, gridspec_kw={'height_ratios': [1, 1.3]})
    ax_vi.plot(t_ms, v, color=AZUL, lw=2.6)
    ax_vi.set_ylim(-140, 140)
    ax_vi.set_yticks([-120, 0, 120])
    ax_vi.set_ylabel('$v$ (V)', color=AZUL)
    ax_i = ax_vi.twinx()
    ax_i.spines['right'].set_visible(True)
    ax_i.grid(False)
    ax_i.plot(t_ms, i, color=NARANJA, lw=2.6)
    ax_i.set_ylim(-14, 14)
    ax_i.set_yticks([-10, 0, 10])
    ax_i.set_ylabel('$i$ (A)', color=NARANJA)
    ax_vi.axhline(0, color=TEXTO_2, lw=1)
    ax_vi.text(14.6, 124, '$v(t)$', color=AZUL, fontsize=19, ha='center', va='bottom')
    ax_vi.text(10.4, -132, '$i(t)$', color=NARANJA, fontsize=19, va='bottom')

    ax_p.plot(t_ms, p, color=TEXTO, lw=2.6)
    ax_p.fill_between(t_ms, p, 0, where=p < 0, color=NARANJA, alpha=0.35, lw=0)
    ax_p.axhline(0, color=TEXTO_2, lw=1)
    ax_p.axhline(promedio, color=AGUA, lw=2, ls='--')
    # El rótulo va sobre el valle de p(t) entre 9.7 y 13.7 ms, donde la curva queda debajo de la recta.
    ax_p.text(11.7, promedio + 25, f'$P = {promedio:.1f}$ W', color=AGUA, fontsize=19, ha='center', va='bottom')
    ax_p.plot([t_max_ms], [promedio + oscilacion], 'o', color=TEXTO, ms=8)
    ax_p.plot([t_min_ms], [promedio - oscilacion], 'o', color=NARANJA, ms=8)
    ax_p.text(t_max_ms + 0.35, promedio + oscilacion, f'{promedio + oscilacion:.1f} W', fontsize=18, va='center')
    minimo = f'{promedio - oscilacion:.1f}'.replace('-', '−')
    ax_p.text(t_min_ms + 0.35, promedio - oscilacion, f'{minimo} W', fontsize=18, va='center', color=NARANJA)
    ax_p.set_ylim(-400, 1080)
    ax_p.set_yticks([-250, 0, 250, 500, 750, 1000])
    ax_p.set_ylabel('$p$ (W)')
    ax_p.set_xlim(0, periodo_ms)
    ax_p.set_xticks([0, 4, 8, 12, 16])
    ax_p.set_xlabel('$t$ (ms)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-potencia-instantanea.png')


def corriente_armonicos(t_s: float | np.ndarray) -> float | np.ndarray:
    """Corriente instantánea del ejemplo de los armónicos (A)."""
    return sum(
        math.sqrt(2) * valor_rms * np.cos(orden * OMEGA_RED * t_s + math.radians(fase))
        for orden, (valor_rms, fase) in ARMONICAS.items()
    )


def derivada_armonicos(t_s: float) -> float:
    """Derivada de la corriente con armónicos (A/s)."""
    return sum(
        -math.sqrt(2) * valor_rms * orden * OMEGA_RED * math.sin(orden * OMEGA_RED * t_s + math.radians(fase))
        for orden, (valor_rms, fase) in ARMONICAS.items()
    )


def armonicos(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original: corriente con armónicos, su fundamental y su valor eficaz."""
    i_rms = math.sqrt(sum(valor_rms**2 for valor_rms, _ in ARMONICAS.values()))
    t_ms = np.linspace(0, 20, 4001)
    i = corriente_armonicos(t_ms / 1000)
    k = int(np.argmax(i))
    paso_s = (t_ms[1] - t_ms[0]) / 1000
    t_pico_s = biseccion(derivada_armonicos, t_ms[k] / 1000 - paso_s, t_ms[k] / 1000 + paso_s)
    i_pico = float(corriente_armonicos(t_pico_s))
    print(
        f'armónicos: Irms = {i_rms:.2f} A, pico {i_pico:.2f} A en {t_pico_s * 1000:.3f} ms, '
        f'factor de cresta {i_pico / i_rms:.3f}'
    )
    valor_1, fase_1 = ARMONICAS[1]
    fundamental = math.sqrt(2) * valor_1 * np.cos(OMEGA_RED * t_ms / 1000 + math.radians(fase_1))

    fig, ax = plt.subplots(figsize=(11, 5.8))
    ax.plot(t_ms, fundamental, color=TEXTO_2, lw=1.8, ls='--', label='fundamental (141.4 A de pico)')
    ax.plot(t_ms, i, color=AZUL, lw=2.8, label='$i(t)$ con armónicas')
    for signo in (1, -1):
        ax.axhline(signo * i_rms, color=AGUA, lw=2)
    ax.text(6.0, i_rms + 6, f'$\\pm I_{{\\mathrm{{rms}}}} = \\pm{i_rms:.2f}$ A', color=AGUA, ha='left', fontsize=18)
    ax.axhline(0, color=TEXTO_2, lw=1)
    ax.plot([t_pico_s * 1000, t_pico_s * 1000 + 10], [i_pico, -i_pico], 'o', color=NARANJA, ms=9)
    ax.annotate(
        f'{i_pico:.2f} A en {t_pico_s * 1000:.3f} ms',
        xy=(t_pico_s * 1000, i_pico),
        xytext=(2.0, 205),
        fontsize=18,
        color=NARANJA,
        arrowprops={'arrowstyle': '-', 'color': NARANJA, 'lw': 1},
    )
    ax.set_xlim(0, 20)
    ax.set_ylim(-275, 240)
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.set_yticks([-200, -100, 0, 100, 200])
    ax.set_xlabel('$t$ (ms)')
    ax.set_ylabel('corriente (A)')
    ax.legend(loc='lower left', fontsize=16, ncol=2)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-armonicos.png')


def perdidas_kw(fp: float) -> float:
    """Pérdidas trifásicas del alimentador con la tensión de la planta fija (kW)."""
    corriente = P_PLANTA / (3 * V_FASE * fp)
    return 3 * corriente**2 * R_ALIMENTADOR / 1000


def potencia_banco_mvar(fp_final: float) -> float:
    """Potencia reactiva del banco para llevar la planta de FP_INICIAL a fp_final (Mvar)."""
    return P_PLANTA * (math.tan(math.acos(FP_INICIAL)) - math.tan(math.acos(fp_final))) / 1e6


def flecha(
    ax: Axes,
    origen: tuple[float, float],
    fin: tuple[float, float],
    color: str,
    ancho: float = 3.0,
    estilo: str = '-|>',
) -> None:
    """Dibuja una flecha entre dos puntos (x, y)."""
    ax.add_patch(
        FancyArrowPatch(origen, fin, arrowstyle=estilo, mutation_scale=24, color=color, lw=ancho, shrinkA=0, shrinkB=0)
    )


def correccion_fp(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original del banco: triángulos de potencia y efecto del fp final sobre el banco y las pérdidas."""
    p_mw = P_PLANTA / 1e6
    q_1 = p_mw * math.tan(math.acos(FP_INICIAL))
    q_2 = p_mw * math.tan(math.acos(FP_FINAL))
    s_1 = p_mw / FP_INICIAL
    s_2 = p_mw / FP_FINAL
    q_c = q_1 - q_2
    print(
        f'corrección: Q1 = {q_1:.3f} Mvar, Q2 = {q_2:.3f} Mvar, QC = {q_c:.3f} Mvar, '
        f'S1 = {s_1:.3f} MVA, S2 = {s_2:.3f} MVA; pérdidas {perdidas_kw(FP_INICIAL):.1f} kW, '
        f'{perdidas_kw(FP_FINAL):.1f} kW y {perdidas_kw(1.0):.1f} kW con fp 1'
    )

    fig, (ax_t, ax_c) = plt.subplots(1, 2, figsize=(14, 6.2), gridspec_kw={'width_ratios': [1, 1.25]})
    ax_t.grid(False)
    ax_t.set_aspect('equal')
    flecha(ax_t, (0, 0), (p_mw, 0), TEXTO)
    flecha(ax_t, (0, 0), (p_mw, q_1), NARANJA)
    flecha(ax_t, (0, 0), (p_mw, q_2), AZUL)
    ax_t.plot([p_mw, p_mw], [0, q_2], color=AZUL, lw=2, ls=':')
    flecha(ax_t, (p_mw + 0.18, q_1), (p_mw + 0.18, q_2), AGUA, ancho=2.6)
    ax_t.plot([p_mw, p_mw + 0.18], [q_1, q_1], color=TEXTO_2, lw=1)
    ax_t.text(p_mw / 2, -0.12, f'$P = {p_mw:.0f}$ MW', ha='center', va='top', fontsize=18)
    ax_t.text(1.0, 1.45, f'$S_1 = {s_1:.3f}$ MVA', color=NARANJA, fontsize=17, rotation=36, ha='center')
    ax_t.text(
        2.0,
        0.50,
        f'$S_2 = {s_2:.3f}$ MVA',
        color=AZUL,
        fontsize=16,
        rotation=18,
        rotation_mode='anchor',
        ha='center',
        va='top',
    )
    ax_t.text(p_mw + 0.28, (q_1 + q_2) / 2, f'$Q_C = {q_c:.3f}$\nMvar', color=AGUA, fontsize=17, va='center')
    ax_t.text(p_mw + 0.05, q_1 + 0.08, f'$Q_1 = {q_1:.3f}$', color=NARANJA, fontsize=16, va='bottom', ha='center')
    ax_t.text(p_mw + 0.08, q_2 / 2, f'$Q_2 = {q_2:.3f}$', color=AZUL, fontsize=16, va='center', ha='left')
    ax_t.set_xlim(-0.1, 4.6)
    ax_t.set_ylim(-0.45, 2.85)
    ax_t.set_xticks([0, 1, 2, 3])
    ax_t.set_yticks([0, 1, 2])
    ax_t.set_xlabel('$P$ (MW)')
    ax_t.set_ylabel('$Q$ (Mvar)')

    fp = np.linspace(FP_INICIAL, 1.0, 400)
    banco = np.array([potencia_banco_mvar(f) for f in fp])
    perdidas = np.array([perdidas_kw(f) for f in fp])
    ax_c.plot(fp, banco, color=AGUA, lw=2.8)
    ax_c.set_ylabel('$Q_C$ del banco (Mvar)', color=AGUA)
    ax_c.set_ylim(0, 2.6)
    ax_c.set_xlim(FP_INICIAL, 1.0)
    ax_c.set_xticks([0.8, 0.85, 0.9, 0.95, 1.0])
    ax_c.set_xlabel('fp final')
    ax_l = ax_c.twinx()
    ax_l.spines['right'].set_visible(True)
    ax_l.grid(False)
    ax_l.plot(fp, perdidas, color=NARANJA, lw=2.8)
    ax_l.set_ylabel('pérdidas del alimentador (kW)', color=NARANJA)
    ax_l.set_ylim(70, 135)
    ax_l.set_yticks([80, 90, 100, 110, 120, 130])
    ax_c.plot([FP_FINAL], [q_c], 'o', color=AGUA, ms=9)
    ax_l.plot([FP_FINAL], [perdidas_kw(FP_FINAL)], 'o', color=NARANJA, ms=9)
    ax_c.text(FP_FINAL - 0.004, q_c + 0.08, f'{q_c:.3f} Mvar', color=AGUA, fontsize=17, ha='right', va='bottom')
    ax_l.text(
        FP_FINAL - 0.004,
        perdidas_kw(FP_FINAL) - 3,
        f'{perdidas_kw(FP_FINAL):.1f} kW',
        color=NARANJA,
        fontsize=17,
        ha='right',
        va='top',
    )
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-correccion-fp.png')


def potencia_envio(
    resistencia: float | np.ndarray, delta_grados: float | np.ndarray
) -> np.complex128 | npt.NDArray[np.complex128]:
    """Potencia compleja trifásica que la barra A inyecta en la línea (MVA), con V_B atrasada delta_grados."""
    v_b = V_B_KV * np.exp(-1j * np.radians(delta_grados))
    # cast: los stubs de numpy pierden el dtype en np.exp y np.conj (dtype[Any]) e infieren float64 para el producto.
    return cast(
        'np.complex128 | npt.NDArray[np.complex128]', V_A_KV * np.conj((V_A_KV - v_b) / (resistencia + 1j * X_LINEA))
    )


def texto_negativo(valor: float, formato: str) -> str:
    """Número con el signo menos tipográfico."""
    return format(valor, formato).replace('-', '−')


def flujo_dos_barras(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original: potencia transportada por la línea en función del ángulo y de la resistencia."""
    exacta = complex(potencia_envio(R_LINEA, DELTA_GRADOS))
    sin_r = complex(potencia_envio(0.0, DELTA_GRADOS))
    p_maxima = V_A_KV * V_B_KV / X_LINEA
    r_q_nula = biseccion(lambda r: float(np.imag(potencia_envio(r, DELTA_GRADOS))), 0.0, R_LINEA)
    print(
        f'dos barras: con R, S_A = {exacta.real:.2f} {exacta.imag:+.2f}j MVA; sin R, '
        f'{sin_r.real:.2f} {sin_r.imag:+.2f}j MVA; máximo sin R {p_maxima:.1f} MW en 90°; '
        f'Q_A = 0 con R = {r_q_nula:.2f} Ω (X/R = {X_LINEA / r_q_nula:.2f})'
    )

    fig, (ax_d, ax_r) = plt.subplots(1, 2, figsize=(14, 6.2))
    delta = np.linspace(0, 90, 400)
    ax_d.plot(delta, potencia_envio(0.0, delta).real, color=AZUL, lw=2.8, label='sin $R$: $V_AV_B$ sen $\\delta/X$')
    ax_d.plot(delta, potencia_envio(R_LINEA, delta).real, color=NARANJA, lw=2.8, ls='--', label='con $R$ (exacta)')
    ax_d.plot([90], [p_maxima], 'o', color=AZUL, ms=9)
    ax_d.text(89, p_maxima - 70, f'{p_maxima:.1f} MW', color=AZUL, fontsize=17, ha='right', va='top')
    ax_d.plot([DELTA_GRADOS], [exacta.real], 'o', color=NARANJA, ms=9)
    ax_d.annotate(
        f'$\\delta = {DELTA_GRADOS:.0f}°$: {exacta.real:.2f} MW',
        xy=(DELTA_GRADOS, exacta.real),
        xytext=(24, 60),
        fontsize=17,
        color=NARANJA,
        arrowprops={'arrowstyle': '-', 'color': NARANJA, 'lw': 1},
    )
    ax_d.set_xlim(0, 92)
    ax_d.set_ylim(0, 700)
    ax_d.set_xticks([0, 15, 30, 45, 60, 75, 90])
    ax_d.set_xlabel('$\\delta$ (grados)')
    ax_d.set_ylabel('$P_A$ (MW)')
    ax_d.legend(loc='upper left', fontsize=16)

    resistencia = np.linspace(0, R_LINEA, 300)
    s_r = potencia_envio(resistencia, DELTA_GRADOS)
    ax_r.plot(resistencia, s_r.real, color=AZUL, lw=2.8, label='$P_A$ (MW)')
    ax_r.plot(resistencia, s_r.imag, color=NARANJA, lw=2.8, label='$Q_A$ (Mvar)')
    ax_r.axhline(0, color=TEXTO_2, lw=1)
    for valor, color, desplazamiento in ((sin_r.real, AZUL, -6), (sin_r.imag, NARANJA, 6)):
        ax_r.plot([0], [valor], 'o', color=color, ms=9)
        ax_r.text(0.3, valor + desplazamiento, f'{valor:.1f}', color=color, fontsize=17, va='center')
    for valor, color, desplazamiento in ((exacta.real, AZUL, -6), (exacta.imag, NARANJA, -7)):
        ax_r.plot([R_LINEA], [valor], 'o', color=color, ms=9)
        ax_r.text(
            R_LINEA - 0.2,
            valor + desplazamiento,
            texto_negativo(valor, '.2f'),
            color=color,
            fontsize=17,
            ha='right',
            va='center',
        )
    ax_r.plot([r_q_nula], [0], 'o', color=TEXTO, ms=8)
    ax_r.text(r_q_nula, 8, f'$Q_A = 0$ con\n$X/R = {X_LINEA / r_q_nula:.2f}$', fontsize=16, ha='center', va='bottom')
    ax_r.set_xlim(0, R_LINEA + 0.2)
    ax_r.set_ylim(-20, 130)
    ax_r.set_xlabel(
        f'$R$ de la línea ($\\Omega$), con $X = {X_LINEA:.0f}\\,\\Omega$ y $\\delta = {DELTA_GRADOS:.0f}°$'
    )
    ax_r.legend(loc='center right', fontsize=16)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-flujo-dos-barras.png')


def balance_alimentador(destinos: list[pathlib.Path]) -> None:
    """Ejemplo original del alimentador: las potencias complejas de los elementos sumadas en el plano P–Q."""
    v_s = V_FASE
    y_1, y_2 = 1 / Z_TRAMO_1, 1 / Z_TRAMO_2
    y_b, y_c, y_k = 1 / Z_CARGA_B, 1 / Z_CARGA_C, 1 / Z_BANCO
    y_bus = np.array([[y_1 + y_2 + y_b, -y_2], [-y_2, y_2 + y_c + y_k]])
    v_b, v_c = np.linalg.solve(y_bus, np.array([y_1 * v_s, 0]))
    i_1 = (v_s - v_b) / Z_TRAMO_1
    i_2 = (v_b - v_c) / Z_TRAMO_2
    elementos = [
        ('carga B', 3 * abs(v_b) ** 2 / np.conj(Z_CARGA_B) / 1e3, AZUL),
        ('carga C', 3 * abs(v_c) ** 2 / np.conj(Z_CARGA_C) / 1e3, AZUL_OSCURO),
        ('tramos', 3 * (abs(i_1) ** 2 * Z_TRAMO_1 + abs(i_2) ** 2 * Z_TRAMO_2) / 1e3, NARANJA),
        ('banco', 3 * abs(v_c) ** 2 / np.conj(Z_BANCO) / 1e3, AGUA),
    ]
    fuente = 3 * v_s * np.conj(i_1) / 1e3
    suma_modulos = sum(abs(s) for _, s, _ in elementos)
    print(
        f'alimentador: fuente {fuente.real:.1f} {fuente.imag:+.1f}j kVA, |S| = {abs(fuente):.1f} kVA; '
        f'suma de |S| de los elementos {suma_modulos:.1f} kVA'
    )

    fig, ax = plt.subplots(figsize=(12, 6.2))
    ax.set_aspect('equal')
    punta = 0j
    rotulos = {
        'carga B': (0.0, 260, 'right'),
        'carga C': (-120, 210, 'right'),
        'tramos': (-120, 60, 'right'),
        'banco': (120, 0, 'left'),
    }
    for nombre, s, color in elementos:
        nueva = punta + s
        flecha(ax, (punta.real, punta.imag), (nueva.real, nueva.imag), color)
        medio = punta + s / 2
        dx, dy, alineacion = rotulos[nombre]
        ax.text(
            medio.real + dx,
            medio.imag + dy,
            f'{nombre}\n{abs(s):.1f} kVA',
            color=color,
            fontsize=16,
            ha=alineacion,
            va='center',
        )
        punta = nueva
    flecha(ax, (0, 0), (fuente.real, fuente.imag), TEXTO, ancho=2.2)
    ax.text(
        2300,
        560,
        f'fuente: {abs(fuente):.1f} kVA',
        fontsize=17,
        rotation=math.degrees(math.atan2(fuente.imag, fuente.real)),
        rotation_mode='anchor',
        ha='center',
    )
    ax.text(
        4550,
        60,
        f'suma de los $|\\mathbf{{S}}|$: {suma_modulos:.1f} kVA\n'
        f'$|\\mathbf{{S}}|$ de la fuente: {abs(fuente):.1f} kVA',
        fontsize=17,
        ha='right',
        va='bottom',
    )
    ax.set_xlim(-100, 4600)
    ax.set_ylim(-150, 2250)
    ax.set_xlabel('$P$ (kW)')
    ax.set_ylabel('$Q$ (kvar)')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-balance-alimentador.png')


MAS_MENOS = ('+', '', '−')


def fuente_fasorial(x: float, abajo: float, arriba: float, rotulo: str) -> elm.Element:
    """Una fuente de tensión fasorial vertical (círculo con + y −, el + arriba), con el rótulo a la izquierda."""
    elm.Line().up().at((x, abajo)).length((arriba - abajo - 3) / 2)
    fuente = elm.SourceV().up().label(rotulo, loc='top', ofst=0.3)
    elm.Line().up().toy(arriba)
    return fuente


def rama_rl(x: float, arriba: float, abajo: float, r: str, x_l: str, loc: str = 'bot', previo: float = 0.5) -> None:
    """Una rama vertical con un resistor y un inductor en serie, de arriba hacia abajo, con conductor hasta abajo."""
    elm.Line().down().at((x, arriba)).length(previo)
    elm.Resistor().down().label(r, loc=loc)
    elm.Inductor().down().label(x_l, loc=loc)
    elm.Line().down().toy(abajo)


def esquema_ejemplo_11_2(destinos: list[pathlib.Path]) -> None:
    """El ejemplo 11.2 del libro, sin figura: 120∠0° V aplicados a Z = 30 − j70 Ω (resistor y capacitor en serie)."""
    ancho, alto = 6, 5
    with esquemas.dibujo() as d:
        fuente_fasorial(0, 0, alto, '$\\mathbf{V} = 120\\angle 0^\\circ$ V')
        elm.Line().right().length(1)
        esquemas.corriente(d, (0.3, alto), 'right', '$\\mathbf{I}$')
        elm.Resistor().right().label('30 Ω')
        elm.Line().right().tox(ancho)
        elm.Line().down().length(1)
        elm.Capacitor().down().label('$-j70$ Ω', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        secundario(ancho / 2, alto / 2 - 0.3, '$\\mathbf{Z} = 30 - j70$ Ω')
    esquemas.guardar(d, destinos, 'esquema-ejemplo-11-2')


def esquema_ejemplo_11_9(destinos: list[pathlib.Path]) -> None:
    """El ejemplo 11.9 del libro, sin figura: la carga en serie que resulta, 25.98 Ω y 212.2 µF, con v e i dadas."""
    ancho, alto = 8, 8
    with esquemas.dibujo() as d:
        elm.Line().up().at((0, 0)).length(2.5)
        elm.SourceSin().up().label('$v = 120\\cos(100\\pi t - 20^\\circ)$ V', loc='top', ofst=0.3).label(
            ('−', '', '+'), loc='bot', color=esquemas.AZUL
        )
        elm.Line().up().toy(alto)
        elm.Line().right().tox(ancho)
        esquemas.corriente(d, (0.6, alto), 'right', '$i = 4\\cos(100\\pi t + 10^\\circ)$ A', largo=1.2)
        elm.Line().down().length(0.5)
        carga_r = elm.Resistor().down().label('$R = 25.98$ Ω', loc='bot')
        elm.Capacitor().down().label('$C = 212.2$ µF', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        secundario(carga_r.center[0] - 2.1, carga_r.end[1], 'carga en serie')
    esquemas.guardar(d, destinos, 'esquema-ejemplo-11-9')


def esquema_ejemplo_11_15(destinos: list[pathlib.Path]) -> None:
    """El ejemplo 11.15 del libro, sin figura: carga de 4 kW con fp 0.8 atrasado y el capacitor en paralelo."""
    xc, xl, alto = 5, 10, 7
    with esquemas.dibujo() as d:
        fuente_fasorial(0, 0, alto, '120 V rms, 60 Hz')
        elm.Line().right().tox(xl)
        esquemas.corriente(d, (0.8, alto), 'right', '$\\mathbf{I}$')
        elm.Dot().at((xc, alto))
        elm.Line().down().at((xc, alto)).length(1)
        esquemas.corriente(d, (xc, alto - 0.1), 'down', '$\\mathbf{I}_C$', loc='bot', largo=0.7)
        elm.Capacitor().down().label('$C = 310.4$ µF', loc='bot')
        elm.Line().down().toy(0)
        elm.Dot()
        esquemas.corriente(d, (xl, alto - 0.1), 'down', '$\\mathbf{I}_L$', loc='bot', largo=0.7)
        rama_rl(xl, alto, 0, '$R$', '$jX_L$', previo=1)
        elm.Line().left().at((xl, 0)).tox(0)
        secundario(xl + 2.4, alto - 3.6, 'carga: 4 kW,')
        secundario(xl + 2.4, alto - 4.2, 'fp 0.8 atrasado')
    esquemas.guardar(d, destinos, 'esquema-ejemplo-11-15')


def esquema_dos_barras(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 11.6: la línea entre las barras A y B, por fase y en valores eficaces."""
    xb, alto = 11, 6
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xb)
        elm.Ground().at((xb / 2, 0))
        fuente_fasorial(0, 0, alto, '$\\mathbf{V}_A = 76.210\\angle 0^\\circ$ kV')
        nodo((0, alto), 'A')
        elm.Line().right().length(1.5)
        esquemas.corriente(d, (0.4, alto), 'right', '$\\mathbf{I}$')
        elm.Resistor().right().label('$R = 9.6$ Ω', loc='bot')
        elm.Line().right().length(1)
        elm.Inductor().right().label('$jX = j32$ Ω', loc='bot')
        elm.Line().right().tox(xb)
        nodo((xb, alto), 'B')
        secundario(xb / 2, alto + 1.5, 'línea de 132 kV y 80 km, por fase (datos supuestos)')
        secundario(2.6, alto + 0.6, '$\\mathbf{S}_A \\rightarrow$')
        secundario(xb - 1.5, alto + 0.6, '$\\rightarrow \\mathbf{S}_B$')
        elm.Line().down().at((xb, alto)).length(1.5)
        elm.SourceV().down().reverse().label('$\\mathbf{V}_B = 74.388\\angle{-12^\\circ}$ kV', loc='bot', ofst=0.3)
        elm.Line().down().toy(0)
    esquemas.guardar(d, destinos, 'esquema-dos-barras')


def esquema_alimentador(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 11.7: alimentador radial de dos tramos, dos cargas y un banco, por fase."""
    xb, xc, xk, alto = 8, 16, 20, 8
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xk)
        elm.Ground().at((xb / 2, 0))
        secundario(xb / 2 + 1.4, -0.5, 'neutro')
        fuente_fasorial(0, 0, alto, '$\\mathbf{V}_S = 7.621\\angle 0^\\circ$ kV')
        nodo((0, alto), 'S')
        elm.Line().right().length(1.5)
        esquemas.corriente(d, (0.5, alto), 'right', '$\\mathbf{I}_1$')
        elm.Resistor().right().label('1.2 Ω')
        elm.Inductor().right().label('$j2.4$ Ω')
        elm.Line().right().tox(xb)
        secundario(xb / 2, alto + 1.5, 'tramo 1')
        nodo((xb, alto), 'B')
        elm.Line().right().length(0.6)
        elm.Resistor().right().label('0.9 Ω')
        elm.Inductor().right().label('$j1.8$ Ω')
        elm.Line().right().tox(xk)
        secundario((xb + xc) / 2, alto + 1.5, 'tramo 2')
        nodo((xc, alto), 'C')
        rama_rl(xb, alto, 0, '60 Ω', '$j30$ Ω')
        secundario(xb + 2.3, 2.2, 'carga B')
        rama_rl(xc, alto, 0, '80 Ω', '$j40$ Ω')
        secundario(xc + 2.3, 2.2, 'carga C')
        elm.Dot().at((xc, 0))
        elm.Line().down().at((xk, alto)).length(2.5)
        elm.Capacitor().down().label('$-j250$ Ω', loc='bot')
        elm.Line().down().toy(0)
        secundario(xk + 1.8, 2.2, 'banco')
        elm.Dot().at((xb, 0))
    esquemas.guardar(d, destinos, 'esquema-alimentador')


def esquema_banco_planta(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 11.8: planta de 3 MW con fp 0.78, alimentador y banco, por fase."""
    xp, xc, alto = 10, 14, 7
    with esquemas.dibujo() as d:
        elm.Line().right().at((0, 0)).tox(xc)
        elm.Ground().at((xp / 2, 0))
        fuente_fasorial(0, 0, alto, '$\\mathbf{V}_S$')
        secundario(-2.2, alto / 2 - 1.4, 'subestación')
        elm.Line().right().length(1.2)
        esquemas.corriente(d, (0.3, alto), 'right', '$\\mathbf{I}$')
        elm.Resistor().right().label('1.5 Ω')
        elm.Inductor().right().label('$j3.0$ Ω')
        elm.Line().right().tox(xc)
        secundario(4.2, alto - 1.0, 'alimentador')
        nodo((xp, alto), 'P')
        secundario((xp + xc) / 2 - 0.5, alto + 2.0, 'barra de la planta: $7.621\\angle 0^\\circ$ kV de fase')
        secundario((xp + xc) / 2 - 0.5, alto + 1.4, '(13.2 kV entre fases)')
        # Banco: un capacitor por fase, con su interruptor (antes abierto, después cerrado).
        elm.Line().down().at((xp, alto)).length(0.5)
        elm.Switch().down().label('banco', loc='top', **NOTA)
        elm.Capacitor().down().label('$C = 25.96$ µF', loc='top')
        elm.Line().down().toy(0)
        elm.Dot()
        rama_rl(xc, alto, 0, '$R$', '$jX$')
        secundario(xc + 2.3, 1.6, 'planta: 3 MW,')
        secundario(xc + 2.3, 1.0, 'fp 0.78 atrasado')
    esquemas.guardar(d, destinos, 'esquema-banco-planta')


def esquemas_propios(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_ejemplo_11_2(destinos)
        esquema_ejemplo_11_9(destinos)
        esquema_ejemplo_11_15(destinos)
        esquema_dos_barras(destinos)
        esquema_alimentador(destinos)
        esquema_banco_planta(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    potencia_instantanea(destinos)
    armonicos(destinos)
    correccion_fp(destinos)
    flujo_dos_barras(destinos)
    balance_alimentador(destinos)
    esquemas_propios(destinos)


if __name__ == '__main__':
    main()
