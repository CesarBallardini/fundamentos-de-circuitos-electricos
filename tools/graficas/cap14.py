"""Gráficas del capítulo 14 a partir de los valores de los apuntes.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap14.py slides/img/cap14 docs/apuntes/img/cap14
"""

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

# Ejemplo 14.7 del libro: RLC serie.
R_7, L_7, C_7, VM_7 = 2.0, 1e-3, 0.4e-6, 20.0

# Ejemplo 14.13 del libro: pasabanda activo (R = 20 kOhm, f1 = 250 Hz, f2 = 3000 Hz, K = 10).
F1_13, F2_13, K_13 = 250.0, 3000.0, 10.0

# Red de tres barras del capítulo 10 (132 kV, 50 Hz, ohmios por fase, datos supuestos).
Z_KM = complex(0.12, 0.40)
LINEAS = {(0, 1): 80 * Z_KM, (0, 2): 120 * Z_KM, (1, 2): 50 * Z_KM}
X_GENERADOR = 25.0
X_RED_EXTERNA = 8.0
Z_CARGA = complex(200, 60)
B_BANCO = 1e-3

# Filtro sintonizado del ejemplo original: misma susceptancia que el banco a 50 Hz, sintonía 4.7, calidad 40.
H_SINTONIA, Q_FILTRO = 4.7, 40.0
X_C_FILTRO = (1 / B_BANCO) / (1 - 1 / H_SINTONIA**2)
X_L_FILTRO = X_C_FILTRO / H_SINTONIA**2
R_FILTRO = H_SINTONIA * X_L_FILTRO / Q_FILTRO

# Filtro antialiasing de la PMU: Butterworth de segundo orden.
FC_PMU, FS_PMU, F_RED = 400.0, 2400.0, 50.0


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


def raiz(funcion, a, b, pasos=200):
    """Busca por bisección una raíz de la función en [a, b] (los signos en los extremos deben ser opuestos)."""
    fa = funcion(a)
    for _ in range(pasos):
        m = (a + b) / 2
        fm = funcion(m)
        if (fm < 0) == (fa < 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def anotar(ax, texto, xy, xytext, **kw):
    """Rótulo con una línea fina hasta el punto."""
    ax.annotate(
        texto,
        xy=xy,
        xytext=xytext,
        fontsize=kw.pop('fontsize', 17),
        color=TEXTO,
        arrowprops={'arrowstyle': '-', 'color': TEXTO_2, 'lw': 1},
        **kw,
    )


def bode_ejemplo_14_3(destinos):
    """Ejemplo 14.3 del libro: diagramas de Bode exactos y asintóticos de 200 jw/((jw + 2)(jw + 10))."""

    def h(w):
        return 200j * w / ((1j * w + 2) * (1j * w + 10))

    w = np.logspace(-1, 3, 2001)
    hw = h(w)
    magnitud = 20 * np.log10(np.abs(hw))
    fase = np.degrees(np.angle(hw))
    # Asíntotas: 10 jw hasta la esquina de 2, meseta de 20 log 20 hasta 10, después -20 dB/década.
    asintota = np.where(w < 2, 20 * np.log10(10 * w), np.where(w < 10, 20 * np.log10(20), 20 * np.log10(200 / w)))

    def fase_asintotica(x):
        # 90° del cero en el origen, menos dos rampas de 45°/década, entre p/10 y 10p.
        def rampa(p):
            return 0.0 if x <= p / 10 else 90.0 if x >= 10 * p else 45.0 * (math.log10(x / p) + 1)

        return 90.0 - rampa(2) - rampa(10)

    fase_a = np.array([fase_asintotica(x) for x in w])
    w_pico = math.sqrt(20)
    g_pico = 20 * math.log10(abs(h(w_pico)))
    g_2 = 20 * math.log10(abs(h(2.0)))
    w_1, w_2 = -6 + math.sqrt(56), 6 + math.sqrt(56)
    print(
        f'bode 14.3: pico {g_pico:.3f} dB en w = {w_pico:.4f}; en w = 2 y 10: {g_2:.3f} dB '
        f'(asintótico {20 * math.log10(20):.3f}); -3 dB en w = {w_1:.4f} y {w_2:.4f}; '
        f'fase en w = 2: {math.degrees(np.angle(h(2.0))):.2f}°'
    )

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9.5), sharex=True)
    ax1.semilogx(w, asintota, color=TEXTO_2, lw=2.0, ls='--', label='asintótico')
    ax1.semilogx(w, magnitud, color=AZUL, lw=3.0, label='exacto')
    ax1.plot([2, 10], [g_2, g_2], 'o', color=AZUL, ms=8)
    ax1.plot([w_pico], [g_pico], 'o', color=NARANJA, ms=9)
    anotar(ax1, f'{g_pico:.2f} dB en ω = √20', (w_pico, g_pico), (12, 31))
    anotar(ax1, f'{g_2:.2f} dB en ω = 2 y 10\n(3.18 dB bajo la asíntota)', (2, g_2), (0.12, 27.5))
    ax1.set_ylim(-5, 35)
    ax1.set_ylabel('$H_{dB}$ (dB)')
    ax1.legend(loc='lower center', fontsize=17, ncol=2)
    ax2.semilogx(w, fase_a, color=TEXTO_2, lw=2.0, ls='--', label='asintótico')
    ax2.semilogx(w, fase, color=AZUL, lw=3.0, label='exacto')
    ax2.set_ylim(-100, 100)
    ax2.set_yticks([-90, -45, 0, 45, 90])
    ax2.set_ylabel('φ (grados)')
    ax2.set_xlabel('ω (rad/s)')
    ax2.legend(loc='upper right', fontsize=17)
    for ax in (ax1, ax2):
        for p in (2, 10):
            ax.axvline(p, color=TEXTO_2, lw=1.0, ls=':')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-bode-ejemplo-14-3.png')


def resonancia_serie(destinos):
    """Ejemplo 14.7 del libro: amplitud de la corriente en función de w, con otras dos resistencias para comparar Q."""
    w0 = 1 / math.sqrt(L_7 * C_7)
    w = np.linspace(44e3, 56e3, 4001)

    def corriente(x, r):
        return VM_7 / np.abs(r + 1j * (x * L_7 - 1 / (x * C_7)))

    a = R_7 / (2 * L_7)
    w_1 = -a + math.sqrt(a**2 + 1 / (L_7 * C_7))
    w_2 = a + math.sqrt(a**2 + 1 / (L_7 * C_7))
    i_0 = corriente(w0, R_7)
    print(
        f'resonancia serie: w0 = {w0:.1f}, w1 = {w_1:.2f}, w2 = {w_2:.2f}, '
        f'I(w0) = {i_0:.3f} A, I(w1) = {corriente(w_1, R_7):.4f} A'
    )

    fig, ax = plt.subplots(figsize=(12, 6.2))
    # Las otras dos curvas usan una fuente de 10 V/Ω · R, para que todas tengan 10 A en la resonancia.
    for r, color, rotulo in (
        (1.0, AGUA, 'R = 1 Ω, $V_m$ = 10 V (Q = 50)'),
        (R_7, AZUL, 'R = 2 Ω, $V_m$ = 20 V (Q = 25)'),
        (5.0, NARANJA, 'R = 5 Ω, $V_m$ = 50 V (Q = 10)'),
    ):
        ax.plot(w / 1e3, corriente(w, r) * r / R_7, color=color, lw=3.0 if r == R_7 else 2.0, label=rotulo)
    ax.axhline(i_0 / math.sqrt(2), color=TEXTO_2, lw=1.2, ls='--')
    for x in (w_1, w_2):
        ax.plot([x / 1e3, x / 1e3], [0, i_0 / math.sqrt(2)], color=TEXTO_2, lw=1.2, ls=':')
        ax.plot([x / 1e3], [i_0 / math.sqrt(2)], 'o', color=AZUL, ms=8)
    ax.plot([w0 / 1e3], [i_0], 'o', color=AZUL, ms=9)
    anotar(ax, '10 A en ω0 = 50 krad/s', (w0 / 1e3, i_0), (51.6, 10.3))
    anotar(ax, f'7.071 A en ω1 = {w_1 / 1e3:.2f} krad/s', (w_1 / 1e3, i_0 / math.sqrt(2)), (44.2, 8.4))
    anotar(ax, f'ω2 = {w_2 / 1e3:.2f} krad/s', (w_2 / 1e3, i_0 / math.sqrt(2)), (52.9, 8.9))
    ax.annotate(
        '', xy=(w_1 / 1e3, 1.0), xytext=(w_2 / 1e3, 1.0), arrowprops={'arrowstyle': '<->', 'color': TEXTO, 'lw': 1.5}
    )
    ax.text(w0 / 1e3, 1.3, 'B = 2 krad/s', ha='center', va='bottom', fontsize=16, color=TEXTO)
    ax.set_xlim(44, 56)
    ax.set_ylim(0, 11.5)
    ax.set_xlabel('ω (krad/s)')
    ax.set_ylabel('I (A)')
    ax.legend(loc='upper left', fontsize=15)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-resonancia-serie.png')


def pasabanda_activo(destinos):
    """Ejemplo 14.13 del libro: módulo de la función de transferencia, esquinas de diseño y -3 dB reales."""
    k_rf = K_13 * (F1_13 + F2_13) / F2_13

    def h(f):
        return k_rf * (1j * f / F1_13) / ((1 + 1j * f / F1_13) * (1 + 1j * f / F2_13))

    f0 = math.sqrt(F1_13 * F2_13)
    k_real = abs(h(f0))
    f_a = raiz(lambda x: abs(h(x)) - k_real / math.sqrt(2), 10, f0)
    f_b = raiz(lambda x: abs(h(x)) - k_real / math.sqrt(2), f0, 1e6)
    print(
        f'pasabanda activo: |H(f0 = {f0:.2f})| = {k_real:.4f}; |H(250)| = {abs(h(F1_13)):.4f}, '
        f'|H(3000)| = {abs(h(F2_13)):.4f}; -3 dB reales {f_a:.2f} y {f_b:.2f} Hz'
    )
    f = np.logspace(1, 5, 2001)
    fig, ax = plt.subplots(figsize=(12, 6.2))
    ax.semilogx(f, np.abs(h(f)), color=AZUL, lw=3.0)
    ax.axhline(k_real, color=TEXTO_2, lw=1.2, ls='--')
    ax.axhline(k_real / math.sqrt(2), color=TEXTO_2, lw=1.2, ls='--')
    ax.text(12, k_real + 0.15, 'K = 10', fontsize=16, color=TEXTO_2, va='bottom')
    ax.text(12, k_real / math.sqrt(2) + 0.15, '0.707 K = 7.07', fontsize=16, color=TEXTO_2, va='bottom')
    for x in (F1_13, F2_13):
        ax.plot([x], [abs(h(x))], 'o', color=NARANJA, ms=9)
    for x in (f_a, f_b):
        ax.plot([x], [k_real / math.sqrt(2)], 'o', color=AZUL, ms=9)
    anotar(ax, f'esquina de diseño\n250 Hz: {abs(h(F1_13)):.2f}', (F1_13, abs(h(F1_13))), (22, 8.3))
    anotar(ax, f'esquina de diseño\n3000 Hz: {abs(h(F2_13)):.2f}', (F2_13, abs(h(F2_13))), (5200, 8.3))
    anotar(ax, f'−3 dB real\n{f_a:.0f} Hz', (f_a, k_real / math.sqrt(2)), (30, 4.6))
    anotar(ax, f'−3 dB real\n{f_b:.0f} Hz', (f_b, k_real / math.sqrt(2)), (9000, 4.6))
    ax.set_xlim(10, 1e5)
    ax.set_ylim(0, 11.5)
    ax.set_xlabel('f (Hz)')
    ax.set_ylabel('$|\\mathbf{H}|$')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-pasabanda-activo.png')


def y_bus(h, banco=False, filtro=False, carga=True):
    """Matriz de admitancias de barra a la armónica h, con las fuentes de tensión apagadas."""
    y = np.zeros((3, 3), dtype=complex)
    for (i, k), z in LINEAS.items():
        y_linea = 1 / complex(z.real, z.imag * h)
        y[i, i] += y_linea
        y[k, k] += y_linea
        y[i, k] -= y_linea
        y[k, i] -= y_linea
    y[0, 0] += 1 / (1j * X_GENERADOR * h)
    y[2, 2] += 1 / (1j * X_RED_EXTERNA * h)
    if carga:
        y[1, 1] += 1 / complex(Z_CARGA.real, Z_CARGA.imag * h)
    if banco:
        y[1, 1] += 1j * B_BANCO * h
    if filtro:
        y[1, 1] += 1 / z_filtro(h)
    return y


def z_filtro(h):
    """Impedancia del filtro sintonizado (R, L y C en serie) a la armónica h."""
    return complex(R_FILTRO, X_L_FILTRO * h - X_C_FILTRO / h)


def z_22(h, **kw):
    """Módulo de la impedancia vista desde la barra 2 a la armónica h."""
    return abs(np.linalg.inv(y_bus(h, **kw))[1, 1])


def filtro_sintonizado(destinos):
    """Ejemplo original: módulo de la impedancia del filtro sintonizado en función del orden armónico."""
    h = np.linspace(1, 15, 2801)
    z = np.array([abs(z_filtro(x)) for x in h])
    h_t = math.sqrt(X_C_FILTRO / X_L_FILTRO)
    z_t = abs(z_filtro(h_t))
    h_a = raiz(lambda x: abs(z_filtro(x)) - math.sqrt(2) * R_FILTRO, 3, h_t)
    h_b = raiz(lambda x: abs(z_filtro(x)) - math.sqrt(2) * R_FILTRO, h_t, 7)
    print(
        f'filtro: R = {R_FILTRO:.4f}, XL = {X_L_FILTRO:.4f}, XC = {X_C_FILTRO:.3f}; '
        f'mínimo {z_t:.4f} ohm en h = {h_t:.4f}; '
        f'media potencia h = {h_a:.5f} y {h_b:.5f}; |Zf(1)| = {abs(z_filtro(1)):.3f}, |Zf(5)| = {abs(z_filtro(5)):.3f}'
    )
    fig, ax = plt.subplots(figsize=(12, 6.2))
    ax.semilogy(h, z, color=AGUA, lw=3.0)
    ax.semilogy(h, X_C_FILTRO / h, color=TEXTO_2, lw=1.6, ls='--', label='$X_C/h$')
    ax.semilogy(h, X_L_FILTRO * h, color=TEXTO_2, lw=1.6, ls=':', label='$hX_L$')
    ax.plot([h_t], [z_t], 'o', color=AGUA, ms=9)
    ax.plot([1, 5], [abs(z_filtro(1)), abs(z_filtro(5))], 'o', color=TEXTO, ms=8)
    anotar(ax, f'R = {z_t:.2f} Ω en h = 4.7 (235 Hz)', (h_t, z_t), (6.3, 3.2))
    anotar(ax, f'{abs(z_filtro(1)):.0f} Ω a 50 Hz (capacitivo)', (1, abs(z_filtro(1))), (2.0, 1600))
    anotar(ax, f'{abs(z_filtro(5)):.1f} Ω en h = 5', (5, abs(z_filtro(5))), (7.0, 14))
    ax.text(10.3, 700, 'inductivo\narriba de 4.7', fontsize=16, color=TEXTO_2)
    ax.text(1.3, 25, 'capacitivo\ndebajo de 4.7', fontsize=16, color=TEXTO_2)
    ax.set_xlim(1, 15)
    ax.set_ylim(2, 3000)
    ax.set_xticks(range(1, 16))
    ax.set_xlabel('orden armónico h (frecuencia = 50 h Hz)')
    ax.set_ylabel('$|\\mathbf{Z}_f|$ (Ω)')
    ax.legend(loc='upper right', fontsize=16)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-filtro-sintonizado.png')


def resonancia_banco_red(destinos):
    """Ejemplo original: barrido de la barra 2 con el banco, sin la carga y con ella, y la estimación sqrt(XC/Xred)."""
    z_red = np.linalg.inv(y_bus(1, carga=False))[1, 1]
    h_est = math.sqrt((1 / B_BANCO) / z_red.imag)
    h = np.linspace(1, 15, 2801)
    vacia = np.array([z_22(x, banco=True, carga=False) for x in h])
    cargada = np.array([z_22(x, banco=True) for x in h])
    hv, zv = extremo(lambda x: z_22(x, banco=True, carga=False), 6, 9, 1.0)
    hc, zc = extremo(lambda x: z_22(x, banco=True), 6, 11, 1.0)
    print(
        f'banco-red: Zred(50 Hz) = {z_red.real:.4f} + j{z_red.imag:.4f}; estimación h = {h_est:.4f}; '
        f'sin carga pico h = {hv:.4f} ({zv:.1f} ohm); con carga pico h = {hc:.4f} ({zc:.2f} ohm)'
    )
    fig, ax = plt.subplots(figsize=(12, 6.2))
    ax.plot(h, vacia, color=NARANJA, lw=2.6, label='banco, red sin carga')
    ax.plot(h, cargada, color=AZUL, lw=3.0, label='banco, red con la carga')
    ax.axvline(h_est, color=TEXTO_2, lw=1.2, ls='--')
    ax.plot([hv], [zv], 'o', color=NARANJA, ms=9)
    ax.plot([hc], [zc], 'o', color=AZUL, ms=9)
    anotar(ax, f'h = {hv:.2f}: {zv:.0f} Ω', (hv, zv), (2.0, 4300))
    anotar(ax, f'h = {hc:.2f}: {zc:.0f} Ω', (hc, zc), (10.2, 2300))
    ax.text(
        h_est - 0.2,
        5450,
        f'estimación $\\sqrt{{S_{{cc}}/Q_C}}$ = {h_est:.2f}',
        fontsize=16,
        color=TEXTO_2,
        ha='right',
        va='top',
    )
    ax.set_xlim(1, 15)
    ax.set_ylim(0, 5500)
    ax.set_xticks(range(1, 16))
    ax.set_xlabel('orden armónico h (frecuencia = 50 h Hz)')
    ax.set_ylabel('$|\\mathbf{Z}_{22}|$ (Ω)')
    ax.legend(loc='upper right', fontsize=16)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-resonancia-banco-red.png')


def barrido_banco_filtro(destinos):
    """Ejemplo original: barrido de la barra 2 sin compensación, con el banco y con el filtro sintonizado."""
    h = np.linspace(1, 15, 2801)
    sin = np.array([z_22(x) for x in h])
    con_banco = np.array([z_22(x, banco=True) for x in h])
    con_filtro = np.array([z_22(x, filtro=True) for x in h])
    hb, zb = extremo(lambda x: z_22(x, banco=True), 6, 11, 1.0)
    hp, zp = extremo(lambda x: z_22(x, filtro=True), 2.5, 4.6, 1.0)
    hm, zm = extremo(lambda x: z_22(x, filtro=True), 4.3, 5.2, -1.0)
    print(
        f'barrido: banco pico h = {hb:.4f} ({zb:.2f} ohm); filtro pico h = {hp:.4f} ({50 * hp:.2f} Hz, {zp:.2f} ohm), '
        f'mínimo h = {hm:.4f} ({zm:.4f} ohm); h = 5: {z_22(5):.2f} sin, {z_22(5, banco=True):.2f} banco, '
        f'{z_22(5, filtro=True):.3f} filtro'
    )
    fig, ax = plt.subplots(figsize=(12, 6.4))
    ax.plot(h, sin, color=AZUL, lw=2.2, label='sin compensación')
    ax.plot(h, con_banco, color=NARANJA, lw=2.6, label='banco de 1 mS')
    ax.plot(h, con_filtro, color=AGUA, lw=3.0, label='filtro sintonizado en 4.7')
    ax.axvline(5, color=TEXTO_2, lw=1.2, ls='--')
    ax.plot([hb], [zb], 'o', color=NARANJA, ms=9)
    ax.plot([hp], [zp], 'o', color=AGUA, ms=9)
    ax.plot([hm], [zm], 'o', color=AGUA, ms=9)
    anotar(ax, f'h = {hb:.2f}: {zb:.0f} Ω', (hb, zb), (9.6, 1080))
    anotar(ax, f'h = {hp:.2f}: {zp:.0f} Ω', (hp, zp), (1.4, 560))
    anotar(ax, f'h = {hm:.2f}: {zm:.1f} Ω', (hm, zm), (5.6, 230))
    ax.text(5.1, 1250, 'quinta armónica', fontsize=16, color=TEXTO_2, ha='left', va='top')
    ax.set_xlim(1, 15)
    ax.set_ylim(0, 1300)
    ax.set_xticks(range(1, 16))
    ax.set_xlabel('orden armónico h (frecuencia = 50 h Hz)')
    ax.set_ylabel('$|\\mathbf{Z}_{22}|$ (Ω)')
    ax.legend(loc='center right', fontsize=16)
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-barrido-banco-filtro.png')


def bode_antialiasing(destinos):
    """Ejemplo original: diagramas de Bode del filtro antialiasing de la PMU (Butterworth de segundo orden)."""
    zeta = 1 / math.sqrt(2)

    def h(f):
        x = np.asarray(f) / FC_PMU
        return 1 / (1 + 2j * zeta * x - x**2)

    f = np.logspace(1, 4, 2001)
    hf = h(f)
    magnitud = 20 * np.log10(np.abs(hf))
    fase = np.degrees(np.angle(hf))
    asintota = np.where(f < FC_PMU, 0.0, -40 * np.log10(f / FC_PMU))
    fase_a = np.clip(-90 * (np.log10(f / FC_PMU) + 1), -180, 0)
    f_alias = FS_PMU - F_RED
    g_alias = 20 * math.log10(abs(h(f_alias)))
    g_nyq = 20 * math.log10(abs(h(FS_PMU / 2)))
    p_50 = math.degrees(np.angle(h(F_RED)))
    f_3 = raiz(lambda x: 20 * math.log10(abs(h(x))) + 3.0103, 100, 1000)
    print(
        f'antialiasing: -3 dB en {f_3:.3f} Hz; fase a 50 Hz {p_50:.3f}°; {g_nyq:.3f} dB en {FS_PMU / 2:.0f} Hz; '
        f'{g_alias:.3f} dB en {f_alias:.0f} Hz'
    )
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9.5), sharex=True)
    ax1.semilogx(f, asintota, color=TEXTO_2, lw=2.0, ls='--', label='asintótico')
    ax1.semilogx(f, magnitud, color=AZUL, lw=3.0, label='exacto')
    ax1.plot([FC_PMU, FS_PMU / 2, f_alias], [-3.0103, g_nyq, g_alias], 'o', color=AZUL, ms=8)
    anotar(ax1, '−3 dB en 400 Hz', (FC_PMU, -3.0103), (60, -22))
    anotar(ax1, f'{g_nyq:.1f} dB en 1200 Hz\n(Nyquist)'.replace('-', '−'), (FS_PMU / 2, g_nyq), (1500, -6))
    anotar(ax1, f'{g_alias:.1f} dB en 2350 Hz'.replace('-', '−'), (f_alias, g_alias), (450, -47))
    ax1.set_ylim(-80, 10)
    ax1.set_ylabel('$H_{dB}$ (dB)')
    ax1.legend(loc='lower left', fontsize=17)
    ax2.semilogx(f, fase_a, color=TEXTO_2, lw=2.0, ls='--', label='asintótico')
    ax2.semilogx(f, fase, color=AZUL, lw=3.0, label='exacto')
    ax2.plot([F_RED], [p_50], 'o', color=NARANJA, ms=9)
    anotar(ax2, f'{p_50:.2f}° a 50 Hz'.replace('-', '−'), (F_RED, p_50), (14, -95))
    ax2.set_ylim(-190, 10)
    ax2.set_yticks([-180, -135, -90, -45, 0])
    ax2.set_ylabel('φ (grados)')
    ax2.set_xlabel('f (Hz)')
    ax2.legend(loc='upper right', fontsize=17)
    for ax in (ax1, ax2):
        ax.axvline(F_RED, color=NARANJA, lw=1.0, ls=':')
        ax.axvline(FS_PMU / 2, color=TEXTO_2, lw=1.0, ls=':')
    fig.tight_layout()
    guardar(fig, destinos, 'grafica-bode-antialiasing.png')


def main():
    """Dibuja las gráficas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    bode_ejemplo_14_3(destinos)
    resonancia_serie(destinos)
    pasabanda_activo(destinos)
    filtro_sintonizado(destinos)
    resonancia_banco_red(destinos)
    barrido_banco_filtro(destinos)
    bode_antialiasing(destinos)


if __name__ == '__main__':
    main()
