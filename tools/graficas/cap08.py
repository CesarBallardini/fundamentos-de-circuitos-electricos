"""Gráficas del capítulo 8 a partir de las fórmulas de los apuntes, y esquemas de los ejemplos originales.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap08.py slides/img/cap08 docs/apuntes/img/cap08
"""

import math
import pathlib
import sys
from typing import TYPE_CHECKING

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
# Se importa como módulo porque este script ya define sus propios colores y su guardar() para las gráficas.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esquemas  # noqa: E402
from esquemas import elm, nodo_suelto, secundario, tierra  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    import numpy.typing as npt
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

# Red de 13.2 kV, 50 Hz, de los ejemplos originales.
V_M = math.sqrt(2) * 13_200 / math.sqrt(3)
OMEGA_RED = 2 * math.pi * 50
L_RED = 13_200**2 / 250e6 / OMEGA_RED
R_RED = 13_200**2 / 250e6 / 10
C_BANCO = 6e6 / (OMEGA_RED * 13_200**2)

# Un instante o una grilla de instantes: las funciones del tiempo de este capítulo aceptan los dos y devuelven
# un valor o una grilla de valores.
type Tiempo = float | npt.NDArray[np.float64]


def guardar(fig: Figure, destinos: list[pathlib.Path], nombre: str) -> None:
    """Guarda la figura en cada carpeta de salida y la cierra."""
    for carpeta in destinos:
        fig.savefig(carpeta / nombre, dpi=150)
    plt.close(fig)


def escalon_desde_reposo(t_seconds: Tiempo, alpha: float, omega_0: float) -> Tiempo:
    """Fracción del valor final de un escalón subamortiguado que parte de v(0) = 0, dv(0)/dt = 0."""
    omega_d = math.sqrt(omega_0**2 - alpha**2)
    envolvente = np.exp(-alpha * t_seconds)
    return 1 - envolvente * (np.cos(omega_d * t_seconds) + alpha / omega_d * np.sin(omega_d * t_seconds))


def primer_maximo_seno_amortiguado(alpha: float, omega_d: float) -> float:
    """Instante exacto del primer máximo de e^(-αt) sen(ωd t): donde tan(ωd t) = ωd/α."""
    return math.atan2(omega_d, alpha) / omega_d


def tres_casos(destinos: list[pathlib.Path]) -> None:
    """Ejemplo 8.5: el mismo RLC en paralelo (1 H, 10 mF, v(0) = 5 V) con tres resistores."""
    # Constantes de los apuntes; los mínimos se calculan exactos, donde se anula dv/dt.
    # Sobreamortiguado: -2 a_1 e^(-2t) = 50 a_2 e^(-50t).
    a_1, a_2 = -5 / 24, 5 + 5 / 24
    t_sobre = math.log(50 * a_2 / (-2 * a_1)) / (50 - 2)
    # Crítico, (A_1 + A_2 t) e^(-αt) con A_1 = 5, A_2 = -50, α = 10: t = 1/α - A_1/A_2.
    t_critico = 1 / 10 - 5 / -50
    # Subamortiguado: dv/dt = e^(-8t) (c cos 6t + s sen 6t), nula donde tan 6t = -c/s.
    c_cos, s_sen = -8 * 5 + 6 * (-20 / 3), -8 * (-20 / 3) - 6 * 5
    t_sub = math.atan2(-c_cos, s_sen) / 6

    def sobre(t: Tiempo) -> Tiempo:
        return a_1 * np.exp(-2 * t) + a_2 * np.exp(-50 * t)

    def critico(t: Tiempo) -> Tiempo:
        return (5 - 50 * t) * np.exp(-10 * t)

    def sub(t: Tiempo) -> Tiempo:
        return (5 * np.cos(6 * t) - 20 / 3 * np.sin(6 * t)) * np.exp(-8 * t)

    t_seconds = np.linspace(0, 1.0, 800)
    casos = [
        ('sobreamortiguado\n$R = 1.923\\ \\Omega$', sobre, t_sobre, AZUL),
        ('críticamente amortiguado\n$R = 5\\ \\Omega$', critico, t_critico, AGUA),
        ('subamortiguado\n$R = 6.25\\ \\Omega$', sub, t_sub, NARANJA),
    ]
    fig, ejes = plt.subplots(1, 3, figsize=(13, 4.6), sharey=True)
    for numero, (ax, (rotulo, v_de_t, t_min, color)) in enumerate(zip(ejes, casos, strict=True), start=1):
        ax.plot(t_seconds, v_de_t(t_seconds), color=color, lw=2.8)
        ax.axhline(0, color=TEXTO_2, lw=1)
        ax.set_title(rotulo, fontsize=19, color=TEXTO)
        ax.set_xlabel('$t$ (s)')
        ax.set_xlim(0, 1.0)
        ax.set_xticks([0, 0.5, 1.0])
        print(f'tres casos, {numero}: minimo {v_de_t(t_min):.3f} V en {t_min:.4f} s')
    ejes[0].set_ylabel('$v$ (V)')
    ejes[0].set_ylim(-1.2, 5.3)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-tres-casos.png')


def conexion_banco(destinos: list[pathlib.Path]) -> None:
    """Conexión de un banco descargado en el pico de la tensión: modelo de cd del ejemplo de la sección 8.5."""
    alpha = R_RED / (2 * L_RED)
    omega_0 = 1 / math.sqrt(L_RED * C_BANCO)
    omega_d = math.sqrt(omega_0**2 - alpha**2)

    def corriente(t: Tiempo) -> Tiempo:
        return V_M / (omega_d * L_RED) * np.exp(-alpha * t) * np.sin(omega_d * t)

    t_seconds = np.linspace(0, 6e-3, 6000)
    i_amperes = corriente(t_seconds)
    v_volts = V_M * escalon_desde_reposo(t_seconds, alpha, omega_0)
    t_ms = t_seconds * 1000
    # Picos exactos: la corriente donde tan(ωd t) = ωd/α; la tensión en t = π/ωd.
    t_i = primer_maximo_seno_amortiguado(alpha, omega_d)
    t_v = math.pi / omega_d
    i_max = float(corriente(t_i))
    v_max = V_M * float(escalon_desde_reposo(t_v, alpha, omega_0))
    print(
        f'banco: f0 = {omega_0 / (2 * math.pi):.1f} Hz, i max {i_max:.0f} A en {t_i * 1000:.3f} ms, '
        f'v max {v_max / 1000:.2f} kV = {v_max / V_M:.3f} Vm en {t_v * 1000:.3f} ms'
    )

    fig, (ax_i, ax_v) = plt.subplots(2, 1, figsize=(10, 6.4), sharex=True)
    ax_i.plot(t_ms, i_amperes / 1000, color=NARANJA, lw=2.5)
    ax_i.axhline(0, color=TEXTO_2, lw=1)
    ax_i.axhline(0.371, color=TEXTO_2, lw=1.2, ls='--')
    ax_i.text(6, 0.45, 'nominal 0.37 kA', ha='right', va='bottom', fontsize=17, color=TEXTO)
    ax_i.plot([t_i * 1000], [i_max / 1000], 'o', color=NARANJA, ms=8)
    ax_i.annotate(
        f'{i_max / 1000:.2f} kA en {t_i * 1000:.2f} ms',
        xy=(t_i * 1000, i_max / 1000),
        xytext=(1.3, 2.25),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_i.set_ylabel('$i$ (kA)')
    ax_i.set_ylim(-2.9, 3.1)

    ax_v.plot(t_ms, v_volts / 1000, color=AZUL, lw=2.5)
    ax_v.axhline(V_M / 1000, color=TEXTO_2, lw=1.2, ls='--')
    ax_v.text(3.1, V_M / 1000 + 0.8, '$V_m$ = 10.78 kV', ha='center', va='bottom', fontsize=17, color=TEXTO)
    ax_v.plot([t_v * 1000], [v_max / 1000], 'o', color=AZUL, ms=8)
    ax_v.annotate(
        f'{v_max / 1000:.2f} kV en {t_v * 1000:.2f} ms',
        xy=(t_v * 1000, v_max / 1000),
        xytext=(2.1, 22.5),
        fontsize=18,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax_v.set_ylabel('$v$ (kV)')
    ax_v.set_ylim(-1, 26)
    ax_v.set_xlabel('$t$ (ms)')
    ax_v.set_xlim(0, 6)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-conexion-banco.png')


def filtro_lc(destinos: list[pathlib.Path]) -> None:
    """Tensión de la carga del filtro LC (1 mH, 2 mF, 800 V) ante un escalón de 100 A, con tres R_d."""
    inductancia, capacidad, i_o = 1e-3, 2e-3, 100.0
    omega_0 = 1 / math.sqrt(inductancia * capacidad)
    z_0 = math.sqrt(inductancia / capacidad)

    def con_rd_de_t(t: Tiempo) -> Tiempo:
        return 800 - 100 * np.exp(-500 * t) * np.sin(500 * t)

    def critico_de_t(t: Tiempo) -> Tiempo:
        return 800 - i_o / capacidad * t * np.exp(-omega_0 * t)

    t_seconds = np.linspace(0, 20e-3, 4000)
    sin_rd = 800 - i_o * z_0 * np.sin(omega_0 * t_seconds)
    con_rd = con_rd_de_t(t_seconds)
    critico = critico_de_t(t_seconds)
    t_ms = t_seconds * 1000
    # Mínimos exactos: con R_d = 0.5 Ω donde tan(500 t) = 1; en el crítico en t = 1/ω0; sin R_d, 800 - I_o Z_0.
    t_min = primer_maximo_seno_amortiguado(500, 500)
    v_min = float(con_rd_de_t(t_min))
    print(
        f'filtro: minimo {v_min:.2f} V en {t_min * 1000:.3f} ms; '
        f'critico {float(critico_de_t(1 / omega_0)):.2f} V en {1000 / omega_0:.3f} ms; sin Rd {800 - i_o * z_0:.2f} V'
    )

    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.plot(t_ms, sin_rd, color=TEXTO_2, lw=1.8, ls='--', label='sin $R_d$')
    ax.plot(t_ms, critico, color=AGUA, lw=2.2, label='$R_d$ = 0.354 Ω')
    ax.plot(t_ms, con_rd, color=AZUL, lw=2.8, label='$R_d$ = 0.5 Ω')
    ax.plot([t_min * 1000], [v_min], 'o', color=AZUL, ms=8)
    ax.annotate(
        f'{v_min:.1f} V en {t_min * 1000:.2f} ms',
        xy=(t_min * 1000, v_min),
        xytext=(4.5, 706),
        fontsize=19,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.set_xlim(0, 20)
    ax.set_ylim(700, 880)
    ax.set_xlabel('$t$ (ms)')
    ax.set_ylabel('$v_o$ (V)')
    fig.legend(loc='upper center', ncol=3, fontsize=18, handlelength=1.6, columnspacing=1.2, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    guardar(fig, destinos, 'grafica-filtro-lc.png')


def ttr(destinos: list[pathlib.Path]) -> None:
    """Tensión transitoria de restablecimiento con L_s = 2.2185 mH, C = 20 nF y tres resistores."""
    capacidad = 20e-9
    omega_0 = 1 / math.sqrt(L_RED * capacidad)
    t_seconds = np.linspace(0, 100e-6, 5000)
    t_us = t_seconds * 1e6
    fig, ax = plt.subplots(figsize=(10, 5.6))
    curvas = [(math.inf, TEXTO_2, '--', 1.8), (300, AGUA, '-', 2.2), (1000, AZUL, '-', 2.8)]
    for r_ohms, color, estilo, ancho in curvas:
        alpha = 0 if math.isinf(r_ohms) else 1 / (2 * r_ohms * capacidad)
        v_kv = V_M * escalon_desde_reposo(t_seconds, alpha, omega_0) / 1000
        rotulo = 'sin $R$' if math.isinf(r_ohms) else f'$R$ = {r_ohms} Ω'
        ax.plot(t_us, v_kv, color=color, lw=ancho, ls=estilo, label=rotulo)
        # Pico exacto: medio período de la oscilación amortiguada, t = π/ωd.
        t_pico = math.pi / math.sqrt(omega_0**2 - alpha**2)
        v_pico_kv = V_M * float(escalon_desde_reposo(t_pico, alpha, omega_0)) / 1000
        print(
            f'TTR R = {r_ohms} ohm: pico {v_pico_kv:.2f} kV = {v_pico_kv * 1000 / V_M:.3f} Vm',
            f'en {t_pico * 1e6:.2f} us',
        )
        if r_ohms == 1000:
            ax.plot([t_pico * 1e6], [v_pico_kv], 'o', color=AZUL, ms=8)
            ax.annotate(
                f'{v_pico_kv:.2f} kV en {t_pico * 1e6:.1f} µs',
                xy=(t_pico * 1e6, v_pico_kv),
                xytext=(25, 22.3),
                fontsize=19,
                color=TEXTO,
                arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
            )
    ax.axhline(V_M / 1000, color=TEXTO_2, lw=1.2, ls=':', label='$V_m$ = 10.78 kV')
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 24.5)
    ax.set_xlabel('$t$ (µs)')
    ax.set_ylabel('$v$ entre contactos (kV)')
    fig.legend(loc='upper center', ncol=4, fontsize=17, handlelength=1.3, columnspacing=1.0, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    guardar(fig, destinos, 'grafica-ttr.png')


def esquema_back_to_back(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la sección 8.3: el banco 1, cargado a V_m, se descarga sobre el banco 2 por 20 µH y 0.05 Ω."""
    x0, x1, alto = 0, 15, 4.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((x0, 0)).tox(x1)
        tierra((x0 + x1) / 2, 0, rotulo=None)

        # Banco 1, cargado a V_m con el + arriba.
        elm.Line().up().at((x0, 0)).length(0.75)
        elm.Capacitor().up().label('$C = 109.61$ µF', loc='top').label(('−', '$v_1$', '+'), loc='bot', color=AZUL)
        elm.Line().up().toy(alto)

        # Lazo entre los bancos: inductancia, resistencia y el interruptor del banco 2.
        elm.Line().right().at((x0, alto)).length(1.5)
        elm.Inductor().right().label('$L = 20$ µH')
        elm.Line().right().length(0.5)
        elm.Resistor().right().label('$R = 0.05\\ \\Omega$')
        elm.Line().right().length(0.5)
        elm.Switch(action='close').right().label('$t = 0$')
        elm.Line().right().tox(x1)

        # Banco 2, descargado, con el + arriba.
        elm.Line().down().length(0.75)
        elm.Capacitor().down().label('$C = 109.61$ µF', loc='bot').label(('+', '$v_2$', '−'), loc='top', color=AZUL)
        elm.Line().down().toy(0)

        esquemas.corriente(d, (x0 + 0.3, alto), 'right')
        secundario(x0, -1.3, 'banco 1: $v_1(0) = V_m$')
        secundario(x1, -1.3, 'banco 2: $v_2(0) = 0$')
    esquemas.guardar(d, destinos, 'esquema-back-to-back')


def esquema_conexion_banco(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la sección 8.5: la red como fuente de cd V_m detrás de R_s y L_s, y el banco descargado."""
    x0, x1, alto = 0, 17, 4.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((x0, 0)).tox(x1)
        tierra((x0 + x1) / 2, 0, rotulo=None)

        # Red: fuente de cd V_m con el + arriba, y su impedancia de cortocircuito.
        elm.Line().up().at((x0, 0)).length(0.75)
        elm.SourceV().up().label('$V_m = 10.778$ kV', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().length(1.5)
        elm.Resistor().right().label('$R_s = 0.0697\\ \\Omega$')
        elm.Line().right().length(2)
        elm.Inductor().right().label('$L_s = 2.2185$ mH')
        elm.Line().right().length(0.5)
        elm.Switch(action='close').right().label('$t = 0$')
        elm.Line().right().tox(x1)

        # Banco descargado, con el + arriba.
        elm.Line().down().length(0.75)
        elm.Capacitor().down().label('$C = 109.61$ µF', loc='bot').label(('+', '$v$', '−'), loc='top', color=AZUL)
        elm.Line().down().toy(0)

        esquemas.corriente(d, (x0 + 0.3, alto), 'right')
        secundario(x0, -1.3, 'red (modelo de cd)')
        secundario(x1, -1.3, 'banco: $v(0) = 0$')
    esquemas.guardar(d, destinos, 'esquema-conexion-banco')


def esquema_filtro_lc(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la sección 8.6: bus de 800 V, L con R_d en paralelo, C y la carga de 100 A (fuente de corriente)."""
    xa, xs, xo, xc = 0, 3, 11, 15
    alto, arriba = 4.5, 7
    with esquemas.dibujo() as d:
        elm.Line().right().at((xa, 0)).tox(xc)
        tierra((xa + xs) / 2 + 3, 0, rotulo=None)

        # Bus de 800 V con el + arriba, hasta el nodo s.
        elm.Line().up().at((xa, 0)).length(0.75)
        elm.SourceV().up().label('800 V', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().tox(xs)

        # Paralelo de L (arriba) y R_d (abajo) entre s y o.
        elm.Line().right().at((xs, alto)).length((xo - xs - 3) / 2)
        elm.Resistor().right().label('$R_d = 0.5\\ \\Omega$').label(('+', '$v$', '−'), loc='bot', color=AZUL)
        elm.Line().right().tox(xo)
        elm.Line().up().at((xs, alto)).toy(arriba)
        elm.Line().right().length((xo - xs - 3) / 2)
        elm.Inductor().right().label('$L = 1$ mH')
        elm.Line().right().tox(xo)
        elm.Line().down().toy(alto)
        esquemas.corriente(d, (xs + 0.1, arriba), 'right')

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


def esquema_ttr(destinos: list[pathlib.Path]) -> None:
    """Ejemplo de la sección 8.7: fuente de cd V_m, L_s, C y R en la barra, y el interruptor que abre la falla."""
    xa, xb, xr, xf = 0, 9, 12.5, 19
    alto = 4.5
    with esquemas.dibujo() as d:
        elm.Line().right().at((xa, 0)).tox(xf)
        tierra((xa + xb) / 2, 0, rotulo=None)

        # Red: fuente de cd V_m con el + arriba y su inductancia, hasta la barra.
        elm.Line().up().at((xa, 0)).length(0.75)
        elm.SourceV().up().label('$V_m = 10.778$ kV', loc='top')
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
        elm.Resistor().down().label('$R = 1000\\ \\Omega$', loc='bot')
        elm.Line().down().toy(0)

        # Interruptor que abre en t = 0, con la tensión entre sus contactos, y la falla franca en sus bornes.
        elm.Line().right().at((xr, alto)).length(0.75)
        elm.Switch(action='open').right().label('$t = 0$', loc='bot').label(('+', '$v$', '−'), loc='top', color=AZUL)
        elm.Line().right().tox(xf)
        elm.Line().down().toy(0)

        nodo_suelto(xb, alto, 'barra')
        secundario(xa, -1.3, 'red (modelo de cd)')
        secundario(xf + 0.9, alto / 2, 'falla')
    esquemas.guardar(d, destinos, 'esquema-ttr')


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    tres_casos(destinos)
    conexion_banco(destinos)
    filtro_lc(destinos)
    ttr(destinos)
    esquema_back_to_back(destinos)
    esquema_conexion_banco(destinos)
    esquema_filtro_lc(destinos)
    esquema_ttr(destinos)


if __name__ == '__main__':
    main()
