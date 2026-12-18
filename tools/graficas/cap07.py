"""Gráficas y esquemas propios del capítulo 7.

Gráficas (matplotlib, a partir de las fórmulas de los apuntes): ejemplo 7.11 y corriente de cortocircuito.
Esquemas (schemdraw, estilo común de esquemas.py): resistor de descarga, precarga del enlace de cd, bobina de disparo
y la red vista desde una falla.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap07.py slides/img/cap07 docs/apuntes/img/cap07
"""

import math
import pathlib
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# python -I no agrega la carpeta del script a sys.path; el estilo común de los esquemas vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from esquemas import AZUL, NARANJA, NOTA, TEXTO, TEXTO_2, corriente, dibujo, elm, guardar, nodo, secundario  # noqa: E402

AGUA = '#00b894'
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


def ejemplo_7_11(destinos: list[pathlib.Path]) -> None:
    """v(t) e i(t) del ejemplo 7.11: v continua, i salta de -1 A a 2 A en t = 0."""
    t_neg = np.linspace(-2.5, 0, 50)
    t_pos = np.linspace(0, 8, 400)
    v_pos = 20 - 10 * np.exp(-0.6 * t_pos)
    i_pos = 1 + np.exp(-0.6 * t_pos)

    fig, (ax_v, ax_i) = plt.subplots(2, 1, figsize=(6.2, 6.0), sharex=True)
    ax_v.plot(t_neg, np.full_like(t_neg, 10.0), color=AZUL, lw=2.5)
    ax_v.plot(t_pos, v_pos, color=AZUL, lw=2.5)
    ax_v.axhline(20, color=TEXTO_2, lw=1, ls='--')
    ax_v.set_ylabel('$v$ (V)')
    ax_v.set_ylim(0, 23)
    ax_v.text(8, 21, '$v(\\infty) = 20$ V', ha='right', va='bottom', color=TEXTO, fontsize=19)
    ax_v.text(-2.4, 11, '10 V', ha='left', va='bottom', color=TEXTO, fontsize=19)
    ax_v.text(1.0, 6.5, '$v$ continua en $t = 0$', color=TEXTO, fontsize=19)

    ax_i.plot(t_neg, np.full_like(t_neg, -1.0), color=NARANJA, lw=2.5)
    ax_i.plot(t_pos, i_pos, color=NARANJA, lw=2.5)
    ax_i.plot([0, 0], [-1, 2], color=NARANJA, lw=1.2, ls=':')
    ax_i.plot([0], [-1], 'o', color=NARANJA, mfc='white', ms=8)
    ax_i.plot([0], [2], 'o', color=NARANJA, ms=8)
    ax_i.axhline(1, color=TEXTO_2, lw=1, ls='--')
    ax_i.set_ylabel('$i$ (A)')
    ax_i.set_ylim(-2.1, 2.6)
    ax_i.set_xlabel('$t$ (s)')
    ax_i.text(0.25, 2.05, '$i(0^+) = 2$ A', color=TEXTO, fontsize=19)
    ax_i.text(-2.4, -1.25, '$i(0^-) = -1$ A', color=TEXTO, fontsize=19, va='top')
    ax_i.set_xticks([-2, 0, 2, 4, 6, 8])
    ax_i.text(8, 1.1, '$i(\\infty) = 1$ A', ha='right', va='bottom', color=TEXTO, fontsize=19)
    ax_i.set_xlim(-2.5, 8)

    fig.tight_layout()
    for carpeta in destinos:
        fig.savefig(carpeta / 'grafica-ejemplo-7-11.png', dpi=150)
    plt.close(fig)


def cortocircuito(destinos: list[pathlib.Path]) -> None:
    """Corriente de cortocircuito con falla en el cruce por cero de la tensión (alfa = 0)."""
    v_fase = 13_200 / math.sqrt(3)
    v_m = math.sqrt(2) * v_fase
    z = v_fase / 10_000
    x_sobre_r = 14.14
    r = z / math.sqrt(1 + x_sobre_r**2)
    omega = 2 * math.pi * 50
    l_henry = x_sobre_r * r / omega
    tau_seconds = l_henry / r
    i_m = v_m / z
    theta = math.atan(x_sobre_r)

    t_seconds = np.linspace(0, 0.120, 4000)
    i_ca = i_m * np.sin(omega * t_seconds - theta) / 1000
    i_cd = i_m * math.sin(theta) * np.exp(-t_seconds / tau_seconds) / 1000
    i_total = i_ca + i_cd
    t_ms = t_seconds * 1000

    # El pico es el cero de di/dt en el primer semiciclo; se busca por bisección, no en la grilla de muestreo.
    def derivada(t: float) -> float:
        return omega * math.cos(omega * t - theta) - math.sin(theta) / tau_seconds * math.exp(-t / tau_seconds)

    t_a, t_b = 0.005, 0.015
    for _ in range(60):
        t_medio = (t_a + t_b) / 2
        if derivada(t_a) * derivada(t_medio) <= 0:
            t_b = t_medio
        else:
            t_a = t_medio
    t_pico_seconds = (t_a + t_b) / 2
    i_pico = i_m * (
        math.sin(omega * t_pico_seconds - theta) + math.sin(theta) * math.exp(-t_pico_seconds / tau_seconds)
    )
    i_pico /= 1000
    t_pico_ms = t_pico_seconds * 1000
    i_cd_50 = i_m * math.sin(theta) * math.exp(-0.050 / tau_seconds) / 1000
    print(
        f'tau = {tau_seconds * 1000:.2f} ms, Im = {i_m / 1000:.3f} kA, theta = {math.degrees(theta):.2f} grados, '
        f'pico = {i_pico:.2f} kA en {t_pico_ms:.2f} ms, cd a 50 ms = {i_cd_50:.2f} kA'
    )

    fig, ax = plt.subplots(figsize=(10, 5.6))
    ax.plot(t_ms, i_ca, color=AGUA, lw=1.8, ls='--', label='componente de ca')
    ax.plot(t_ms, i_cd, color=NARANJA, lw=2.2, label='componente de cd')
    ax.plot(t_ms, i_total, color=AZUL, lw=2.5, label='corriente total $i(t)$')
    ax.axhline(0, color=TEXTO_2, lw=1)
    ax.plot([t_pico_ms], [i_pico], 'o', color=AZUL, ms=8)
    ax.annotate(
        f'pico {i_pico:.1f} kA\n($t$ = {t_pico_ms:.2f} ms)',
        xy=(t_pico_ms, i_pico),
        xytext=(15, 25.5),
        fontsize=19,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.axvline(50, color=TEXTO_2, lw=1, ls=':')
    ax.plot([50], [i_cd_50], 'o', color=NARANJA, ms=8)
    ax.annotate(
        f'separación de contactos:\ncd = {i_cd_50:.2f} kA a 50 ms',
        xy=(50, i_cd_50),
        xytext=(54, 24.5),
        fontsize=19,
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
    )
    ax.set_xlim(0, 120)
    ax.set_ylim(-20, 34)
    ax.set_xlabel('$t$ (ms)')
    ax.set_ylabel('corriente (kA)')
    fig.legend(loc='upper center', ncol=3, fontsize=17, handlelength=1.6, columnspacing=1.2, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    for carpeta in destinos:
        fig.savefig(carpeta / 'grafica-cortocircuito.png', dpi=150)
    plt.close(fig)


def esquema_resistor_descarga(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 7.2: la unidad de 5 µF, con su resistor de descarga, se separa de la red."""
    x1, x2, alto = 7, 11, 6
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        red = elm.SourceSin().up().label('$v_{red}$', loc='top').label(('−', '', '+'), loc='bot')
        secundario(red.center[0] - 2.1, red.center[1] - 0.9, 'red de 13.2 kV')
        secundario(red.center[0] - 2.1, red.center[1] - 1.5, '50 Hz')
        elm.Line().up().toy(alto)
        nodo((0, alto), 'fase', loc='top', ofst=(0, 0.1))
        elm.Line().right().at((0, alto)).length(1.5)
        elm.Switch(action='open').right().label('$t = 0$', loc='top')
        elm.Line().right().tox(x2)
        secundario((1.5 + 4.5) / 2, alto - 0.8, 'interruptor')

        elm.Line().down().at((x1, alto)).length(1.5)
        elm.Capacitor().down().label('$C = 5$ µF', loc='top').label(('+', '$v$', '−'), loc='bot', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().down().at((x2, alto)).length(1.5)
        elm.Resistor().down().label('$R$', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().at((x2, 0)).tox(0)
        elm.Dot().at((x1, alto))
        elm.Dot().at((x1, 0))
        nodo((0, 0), 'neutro', loc='bot', ofst=(0, -0.1))

        secundario((x1 + x2) / 2, -0.8, 'unidad de capacitor')
        secundario(x2 + 1.6, alto / 2 - 0.9, 'resistor de')
        secundario(x2 + 1.6, alto / 2 - 1.5, 'descarga')
        secundario(x1 - 2.0, alto / 2 - 1.2, '$v(0) = 10.778$ kV')
    guardar(d, destinos, 'esquema-resistor-descarga')


def esquema_precarga(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 7.5: batería de 800 V, resistor de precarga con contactor y enlace de cd."""
    xa, xb, xc, alto = 2, 7, 10, 5
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1)
        bat = elm.Battery().up().reverse().label('800 V', loc='top').label(('−', '', '+'), loc='bot')
        secundario(bat.center[0] - 1.9, bat.center[1] - 1.0, 'batería')
        elm.Line().up().toy(alto)
        elm.Line().right().tox(xa)
        corriente(d, (0.4, alto), 'right')
        elm.Line().right().length(1)
        elm.Resistor().right().label('$R = 20$ Ω', loc='bot')
        elm.Line().right().tox(xb)
        elm.Line().right().tox(xc)

        # Contactor en paralelo con el resistor: lo pone en cortocircuito al 95 %.
        arriba = alto + 2
        elm.Line().up().at((xa, alto)).toy(arriba)
        elm.Line().right().length(1)
        elm.Switch(action='close').right().label('contactor', loc='top', **NOTA)
        elm.Line().right().tox(xb)
        elm.Line().down().toy(alto)
        secundario((xa + xb) / 2, arriba - 0.7, 'cierra al 95 %')
        elm.Dot().at((xa, alto))
        elm.Dot().at((xb, alto))

        elm.Line().down().at((xc, alto)).length(1)
        elm.Capacitor().down().label('$C = 10$ mF', loc='top').label(('+', '$v$', '−'), loc='bot', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        secundario(xc - 2.6, alto / 2 - 1.1, 'enlace de cd')
    guardar(d, destinos, 'esquema-precarga')


def esquema_bobina_disparo(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 7.6: batería de 110 V, contacto del relé y bobina de 22 Ω y 0.11 H."""
    xb, alto = 7, 7
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(2)
        elm.Battery().up().reverse().label('110 V', loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(alto)
        elm.Line().right().length(1)
        elm.Switch(action='close').right().label('$t = 0$', loc='top')
        elm.Line().right().tox(xb)
        secundario(2.5, alto - 0.8, 'contacto del relé')
        corriente(d, (xb - 1.6, alto), 'right')
        elm.Line().down().at((xb, alto)).length(0.5)
        r = elm.Resistor().down().label('$R = 22$ Ω', loc='bot')
        elm.Inductor().down().label('$L = 0.11$ H', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        secundario(xb - 2.0, r.end[1] + 0.3, 'bobina de')
        secundario(xb - 2.0, r.end[1] - 0.3, 'disparo')
        secundario(xb - 2.0, r.end[1] - 1.1, 'libera con 3 A')
    guardar(d, destinos, 'esquema-bobina-disparo')


def esquema_cortocircuito(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 7.9: la red vista desde la falla, fuente senoidal con R y L en serie."""
    alto = 6
    xf = 12
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        elm.SourceSin().up().label('$V_m$ sen$(\\omega t + \\alpha)$', loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(alto)
        elm.Line().right().length(1)
        elm.Resistor().right().label('$R = 0.0538$ Ω')
        elm.Line().right().length(1)
        elm.Inductor().right().label('$L = 2.42$ mH')
        elm.Line().right().tox(xf)
        corriente(d, (xf - 2.0, alto), 'right')
        secundario(5.0, alto - 1.0, 'red vista desde la barra')
        secundario(5.0, alto - 1.6, '13.2 kV, 50 Hz')
        nodo((xf, alto), 'barra', loc='top', ofst=(0, 0.1))
        elm.Line().down().at((xf, alto)).length(1.5)
        elm.Switch(action='close').down().label('$t = 0$', loc='bot')
        elm.Line().down().toy(0)
        secundario(xf + 1.1, alto / 2 - 0.9, 'falla')
        elm.Line().left().tox(0)
        nodo((0, 0), 'neutro', loc='bot', ofst=(0, -0.1))
    guardar(d, destinos, 'esquema-cortocircuito')


def esquemas(destinos: list[pathlib.Path]) -> None:
    """Dibuja los esquemas con la configuración de fábrica de matplotlib, no con la de las gráficas."""
    with matplotlib.rc_context():
        matplotlib.rcdefaults()
        esquema_resistor_descarga(destinos)
        esquema_precarga(destinos)
        esquema_bobina_disparo(destinos)
        esquema_cortocircuito(destinos)


def main() -> None:
    """Dibuja las gráficas y los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    ejemplo_7_11(destinos)
    cortocircuito(destinos)
    esquemas(destinos)


if __name__ == '__main__':
    main()
