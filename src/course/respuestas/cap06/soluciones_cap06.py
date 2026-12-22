"""Soluciones de los problemas de fin de capítulo del capítulo 6, «Capacitores e inductores».

Cada función problema_6_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Las respuestas que son funciones del tiempo van
como texto (con la fórmula entre signos de dólar, para KaTeX) y, además, como funciones del módulo (tension_6_1,
corriente_6_5, …) que las pruebas comparan con derivadas e integrales numéricas y con simulaciones de ngspice.

Los circuitos se describen por sus nodos: 0 es la referencia. Las formas de onda por tramos se guardan como listas
de instantes y valores (T_6_5, V_6_5, …) leídas de las figuras; el texto de la respuesta se forma con esas mismas
listas.

Para las capacitancias e inductancias equivalentes se reduce serie-paralelo con _serie_c, _paralelo_c (y sus
duales para reactores); las redes que no se reducen así (puentes) se resuelven con _red, que plantea el análisis
nodal de la red con un «peso» por rama (C para capacitores, 1/L para reactores) e inyecta una unidad entre los
terminales.
"""

import numpy as np

TITULO = 'Capacitores e inductores'
ARCHIVO = 'cap06-capacitores-e-inductores'
SECCIONES = {
    '6.2': range(1, 14),
    '6.3': range(14, 34),
    '6.4': range(34, 49),
    '6.5': range(49, 67),
    '6.6': range(67, 83),
    'Mayor extensión': range(83, 87),
}
PROBLEMAS = range(1, 87)


def _inversa_suma(*valores):
    """1/Σ(1/x): capacitores en serie o reactores en paralelo."""
    return 1.0 / sum(1.0 / x for x in valores)


def _serie_c(*capacitancias):
    """Capacitancia equivalente de capacitores en serie."""
    return _inversa_suma(*capacitancias)


def _paralelo_c(*capacitancias):
    """Capacitancia equivalente de capacitores en paralelo."""
    return float(sum(capacitancias))


def _serie_l(*inductancias):
    """Inductancia equivalente de reactores en serie."""
    return float(sum(inductancias))


def _paralelo_l(*inductancias):
    """Inductancia equivalente de reactores en paralelo."""
    return _inversa_suma(*inductancias)


def _red(ramas, a, b):
    """Peso equivalente entre a y b de una red de ramas (n1, n2, peso), por análisis nodal.

    El peso es el de una admitancia: la capacitancia para capacitores (Y = jωC) o la inversa de la inductancia para
    reactores (Y = 1/(jωL)); el factor jω se cancela. Se inyecta una unidad en a, b es la referencia, y el peso
    equivalente es la inversa del «potencial» que toma a.
    """
    nodos = sorted({n for r in ramas for n in r[:2]} - {b})
    k = {n: i for i, n in enumerate(nodos)}
    matriz = np.zeros((len(nodos), len(nodos)))
    for n1, n2, peso in ramas:
        for x, y in ((n1, n2), (n2, n1)):
            if x in k:
                matriz[k[x], k[x]] += peso
                if y in k:
                    matriz[k[x], k[y]] -= peso
    inyeccion = np.zeros(len(nodos))
    inyeccion[k[a]] = 1.0
    potencial = np.linalg.solve(matriz, inyeccion)
    return float(1.0 / potencial[k[a]])


def _numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    texto = f'{x:.4g}'
    return texto.replace('-', '−')


def _tramos(limites, valores, unidad_t='ms', escala_t=1e3):
    """Texto de una función constante por tramos: «20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms»."""
    partes = []
    for (t0, t1), v in zip(zip(limites[:-1], limites[1:], strict=True), valores, strict=True):
        partes.append(f'{_numero(v)} en {_numero(t0 * escala_t)} < t < {_numero(t1 * escala_t)} {unidad_t}')
    return '; '.join(partes)


def _pendientes(instantes, valores):
    """Pendiente de cada tramo de una forma de onda lineal por tramos."""
    return list(np.diff(valores) / np.diff(instantes))


def _por_tramos(t, limites, valores, fuera=0.0):
    """Evalúa una función constante por tramos (valor k en limites[k] < t < limites[k+1]); fuera, el valor dado."""
    t = np.asarray(t, dtype=float)
    indice = np.searchsorted(limites, t, side='right') - 1
    dentro = (indice >= 0) & (indice < len(valores))
    return np.where(dentro, np.asarray(valores, dtype=float)[np.clip(indice, 0, len(valores) - 1)], fuera)


# --- Sección 6.2: capacitores ---


def tension_6_1(t):
    """Tensión del capacitor del problema 6.1, en volts."""
    return 2 * t * np.exp(-3 * t)


def corriente_6_1(t):
    """Corriente i = C dv/dt del problema 6.1 (C = 5 F), derivada a mano, en amperes."""
    return 10 * (1 - 3 * t) * np.exp(-3 * t)


def potencia_6_1(t):
    """Potencia p = v·i del problema 6.1, en watts."""
    return 20 * t * (1 - 3 * t) * np.exp(-6 * t)


def problema_6_1():
    """Capacitor de 5 F con una tensión v = 2t·e^(−3t) V.

    Planteo: i = C dv/dt con la regla del producto, y p = v·i.
    """
    return {
        'i(t) [A]': '$10(1-3t)e^{-3t}$',
        'p(t) [W]': '$20t(1-3t)e^{-6t}$',
        'metodo': 'i = C dv/dt (regla del producto) y p = v·i.',
    }


def corriente_6_2(t):
    """Corriente del capacitor de 20 µF del problema 6.2, en amperes (con v = 1000 cos 377t V)."""
    return -20e-6 * 1000 * 377 * np.sin(377 * t)


def problema_6_2():
    """Capacitor de 20 µF cuya energía almacenada es 10 cos²(377t) J.

    Planteo: w = C v²/2 da v = ±1000 cos 377t V; se toma el signo positivo y se deriva: i = C dv/dt.
    """
    return {
        'v(t) [V]': r'$1000\cos 377t$',
        'i(t) [A]': r'$-7.54\sin 377t$',
        'metodo': 'v = √(2w/C) y luego i = C dv/dt.',
        'nota': 'La energía no fija el signo de v: con v = −1000 cos 377t V la corriente cambia de signo.',
    }


def problema_6_3():
    """Capacitor de 40 mF cuya tensión pasa de 160 V a 220 V en 5 s."""
    return {'i media [A]': 40e-3 * (220 - 160) / 5, 'metodo': 'i media = C·Δv/Δt.'}


def tension_6_4(t):
    """Tensión del capacitor de 2 F del problema 6.4, en volts."""
    return 1.75 - 0.75 * np.cos(4 * t)


def problema_6_4():
    """Capacitor de 2 F recorrido por i = 6 sen 4t A, con v(0) = 1 V.

    Planteo: v(t) = v(0) + (1/C)∫₀ᵗ i dτ = 1 + 0.75(1 − cos 4t).
    """
    return {'v(t) [V]': r'$1.75-0.75\cos 4t$', 'metodo': 'v(t) = v(0) + (1/C)∫₀ᵗ i dτ.'}


# Figura 6.45: triángulo 0 → 10 V en 2 ms, baja a −10 V en 6 ms y vuelve a 0 en 8 ms.
T_6_5 = [0.0, 2e-3, 6e-3, 8e-3]
V_6_5 = [0.0, 10.0, -10.0, 0.0]


def corriente_6_5(t):
    """Corriente i = C dv/dt del problema 6.5 (C = 4 µF), en amperes; cero fuera de 0 < t < 8 ms."""
    return _por_tramos(t, T_6_5, [4e-6 * m for m in _pendientes(T_6_5, V_6_5)])


def problema_6_5():
    """Capacitor de 4 µF con la tensión triangular de la figura 6.45 (±10 V, 8 ms).

    Planteo: en cada tramo recto la corriente es C por la pendiente (±5000 V/s).
    """
    corrientes = [4e-6 * m * 1e3 for m in _pendientes(T_6_5, V_6_5)]
    return {'i(t) [mA]': _tramos(T_6_5, corrientes), 'metodo': 'i = C dv/dt con la pendiente de cada tramo.'}


# Figura 6.46: sube a 10 V en 2 ms, se mantiene hasta 4 ms, baja a −10 V en 8 ms, se mantiene hasta 10 ms y
# vuelve a 0 en 12 ms.
T_6_6 = [0.0, 2e-3, 4e-3, 8e-3, 10e-3, 12e-3]
V_6_6 = [0.0, 10.0, 10.0, -10.0, -10.0, 0.0]


def corriente_6_6(t):
    """Corriente i = C dv/dt del problema 6.6 (C = 30 µF), en amperes."""
    return _por_tramos(t, T_6_6, [30e-6 * m for m in _pendientes(T_6_6, V_6_6)])


def problema_6_6():
    """Capacitor de 30 µF con la tensión trapezoidal de la figura 6.46 (±10 V, 12 ms)."""
    corrientes = [30e-6 * m * 1e3 for m in _pendientes(T_6_6, V_6_6)]
    return {'i(t) [mA]': _tramos(T_6_6, corrientes), 'metodo': 'i = C dv/dt con la pendiente de cada tramo.'}


def tension_6_7(t):
    """Tensión del capacitor de 50 mF del problema 6.7, en volts."""
    return 10 + 0.04 * t**2


def problema_6_7():
    """Capacitor de 50 mF con 10 V en t = 0, recorrido por i = 4t mA."""
    return {'v(t) [V]': '$10+0.04t^2$', 'metodo': 'v(t) = v(0) + (1/C)∫₀ᵗ i dτ = 10 + 4×10⁻³ t²/(2·0.05).'}


def corriente_6_8(t):
    """Corriente del capacitor de 4 mF del problema 6.8 para t > 0, en amperes."""
    return -24.4 * np.exp(-100 * t) + 26.4 * np.exp(-600 * t)


def problema_6_8():
    """Capacitor de 4 mF a 50 V hasta t = 0; después v = A e^(−100t) + B e^(−600t), con i(0⁺) = 2 A.

    Planteo: continuidad de la tensión, A + B = 50, y la corriente inicial, C(−100A − 600B) = 2.
    """
    c = 4e-3
    a, b = np.linalg.solve([[1.0, 1.0], [-100 * c, -600 * c]], [50.0, 2.0])
    return {
        'a) A [V]': float(a),
        'a) B [V]': float(b),
        'b) w(0) [J]': 0.5 * c * 50.0**2,
        'c) i(t) [A]': '$-24.4e^{-100t}+26.4e^{-600t}$',
        'metodo': 'Continuidad de v en t = 0 e i(0) = C dv/dt(0); w = Cv²/2; i = C dv/dt.',
    }


def problema_6_9():
    """Capacitor de 0.5 F recorrido por i = 6(1 − e^(−t)) A, descargado en t = 0; v y p en t = 2 s.

    Planteo: v(t) = (1/C)∫₀ᵗ i dτ = 12(t − 1 + e^(−t)).
    """
    t = 2.0
    v = 12 * (t - 1 + np.exp(-t))
    i = 6 * (1 - np.exp(-t))
    return {'v(2 s) [V]': float(v), 'p(2 s) [W]': float(v * i), 'metodo': 'v = (1/C)∫₀ᵗ i dτ y p = v·i.'}


# Figura 6.47: sube a 16 V en 1 µs, se mantiene hasta 3 µs y baja a 0 en 4 µs.
T_6_10 = [0.0, 1e-6, 3e-6, 4e-6]
V_6_10 = [0.0, 16.0, 16.0, 0.0]


def corriente_6_10(t):
    """Corriente i = C dv/dt del problema 6.10 (C = 2 mF), en amperes."""
    return _por_tramos(t, T_6_10, [2e-3 * m for m in _pendientes(T_6_10, V_6_10)])


def problema_6_10():
    """Capacitor de 2 mF con la tensión trapezoidal de la figura 6.47 (16 V, 4 µs)."""
    corrientes = [2e-3 * m / 1e3 for m in _pendientes(T_6_10, V_6_10)]
    return {
        'i(t) [kA]': _tramos(T_6_10, corrientes, 'µs', 1e6),
        'metodo': 'i = C dv/dt con la pendiente de cada tramo (16 V/µs).',
        'nota': 'Las corrientes de 32 kA resultan de rampas de microsegundos sobre 2 mF; el dato es el impreso.',
    }


# Figura 6.48: corriente de 15 mA (0–2 s), −10 mA (2–4 s), 0 (4–6 s) y 10 mA (6–8 s); cero después.
T_6_11 = [0.0, 2.0, 4.0, 6.0, 8.0]
I_6_11 = [15e-3, -10e-3, 0.0, 10e-3]


def tension_6_11(t):
    """Tensión del capacitor de 4 mF del problema 6.11 (v(0) = 10 V), en volts, integrada por tramos."""
    return _integra_tramos(t, T_6_11, I_6_11, 10.0, 1 / 4e-3)


def problema_6_11():
    """Capacitor de 4 mF con v(0) = 10 V y la corriente escalonada de la figura 6.48.

    Planteo: en cada tramo la tensión cambia en rampa con pendiente i/C; se arrastra el valor final de cada tramo.
    """
    puntos = '; '.join(f'v({_numero(t)} s) = {_numero(float(tension_6_11(t)))} V' for t in T_6_11)
    return {
        'v(t)': f'rectas entre {puntos}; constante después',
        'pendientes [V/s]': [i / 4e-3 for i in I_6_11],
        'metodo': 'v(t) = v(0) + (1/C)∫₀ᵗ i dτ por tramos (pendiente i/C).',
    }


def potencia_6_12(t):
    """Potencia absorbida por el capacitor de 100 mF en paralelo con 12 Ω del problema 6.12, en watts."""
    v = 6 * np.exp(-2000 * t)
    return v * (100e-3 * -2000 * v + v / 12)


def problema_6_12():
    """Capacitor de 100 mF en paralelo con 12 Ω, con tensión 6e^(−2000t) V.

    Planteo: i = C dv/dt + v/R y p = v·i.
    """
    coeficiente = 36 * (100e-3 * -2000 + 1 / 12)
    return {
        'p(t) [W]': f'${_numero(coeficiente).replace("−", "-")}e^{{-4000t}}$',
        'metodo': 'p = v(C dv/dt + v/R).',
        'nota': 'Con 100 mF el capacitor domina y la combinación entrega energía (p < 0). Si el dato fuera '
        '100 µF, p = −4.2e^(−4000t) W.',
    }


def problema_6_13():
    """Red de cd de la figura 6.49 con dos capacitores.

    Nodos: n1–0 30 Ω y C1 (v1); n1–n2 10 Ω; n2–m 20 Ω; fuente de 60 V con + en m; n2–n3 50 Ω; n3–0 C2 (v2).
    Planteo: en cd los capacitores son circuitos abiertos; por el 50 Ω no circula corriente y la malla
    60 V–20 Ω–10 Ω–30 Ω lleva 1 A.
    """
    i = 60.0 / (20 + 10 + 30)
    return {
        'v1 [V]': 30 * i,
        'v2 [V]': 60 - 20 * i,
        'metodo': 'Capacitores abiertos en cd: una sola malla de 60 Ω y divisor de tensión.',
    }


# --- Sección 6.3: capacitores en serie y en paralelo ---


def problema_6_14():
    """Rama de 20 pF en serie con 60 pF, en paralelo con otra de 30 pF en serie con 70 pF."""
    return {
        'Ceq [pF]': _paralelo_c(_serie_c(20, 60), _serie_c(30, 70)),
        'metodo': 'Cada rama serie (producto sobre suma) y luego las dos en paralelo (suma).',
    }


def problema_6_15():
    """Capacitores de 20 µF y 30 µF conectados a 100 V, primero en paralelo y luego en serie.

    Planteo: en paralelo cada uno tiene 100 V; en serie comparten la carga q = Ceq·100 V y v = q/C.
    """
    q = _serie_c(20e-6, 30e-6) * 100
    return {
        'a) w 20 µF [mJ]': 0.5 * 20e-6 * 100**2 * 1e3,
        'a) w 30 µF [mJ]': 0.5 * 30e-6 * 100**2 * 1e3,
        'b) w 20 µF [mJ]': q**2 / (2 * 20e-6) * 1e3,
        'b) w 30 µF [mJ]': q**2 / (2 * 30e-6) * 1e3,
        'metodo': 'w = Cv²/2 en paralelo; en serie, carga común q = Ceq·V y w = q²/(2C).',
    }


def problema_6_16():
    """Figura 6.50: 14 µF entre a y b, en paralelo con C en serie con 80 µF; Ceq = 30 µF.

    Planteo: la rama serie vale 30 − 14 = 16 µF, y 1/C = 1/16 − 1/80.
    """
    rama = 30 - 14
    return {'C [µF]': 1 / (1 / rama - 1 / 80), 'metodo': 'Se despeja C de 14 + C·80/(C + 80) = 30.'}


def problema_6_17():
    """Las tres redes de la figura 6.51 (en F).

    a) 4 F en serie con un nodo que tiene a tierra 3 F, 6 F y la rama 12 F–4 F en serie;
    b) 5 F en la entrada y 6 F en serie hacia un nodo con 4 F y 2 F a tierra;
    c) 2 F en serie, luego (3 F serie 6 F) en paralelo con 4 F, y 3 F a tierra, todo en serie.
    """
    return {
        'a) Ceq [F]': _serie_c(4, _paralelo_c(3, 6, _serie_c(12, 4))),
        'b) Ceq [F]': _paralelo_c(5, _serie_c(6, _paralelo_c(4, 2))),
        'c) Ceq [F]': _serie_c(2, _paralelo_c(_serie_c(3, 6), 4), 3),
        'metodo': 'Reducción serie-paralelo desde el extremo alejado de los terminales.',
    }


def problema_6_18():
    """Figura 6.52, todos los capacitores de 4 µF.

    Nodos: L y R unidos por dos capacitores en paralelo; de L al terminal a, un capacitor directo y otro par en
    serie; lo mismo de R al terminal b. Planteo: 6 µF, 8 µF y 6 µF en serie.
    """
    c = 4.0
    lado = _paralelo_c(c, _serie_c(c, c))
    return {
        'Ceq [µF]': _serie_c(lado, _paralelo_c(c, c), lado),
        'metodo': 'Cada lado: C ∥ (C serie C) = 6 µF; el centro: C ∥ C = 8 µF; las tres partes en serie.',
    }


def problema_6_19():
    """Figura 6.53 (en µF).

    Nodos: a–P 12; P–Q 80 y 40; P–b 12; b–Q 50; Q–D 30, 20 y 10; b–D 60.
    Planteo: Q–D = 60, en serie con 60 da 30; con el 50 en paralelo, 80 entre Q y b; P–Q = 120 en serie con 80
    da 48; más 12 da 60 entre P y b; en serie con el 12 de la entrada.
    """
    qb = _paralelo_c(50, _serie_c(_paralelo_c(30, 20, 10), 60))
    pb = _paralelo_c(12, _serie_c(_paralelo_c(80, 40), qb))
    return {'Ceq [µF]': _serie_c(12, pb), 'metodo': 'Reducción serie-paralelo desde el lado derecho.'}


def problema_6_20():
    """Figura 6.54: tres grupos en serie entre a y b: 1∥1 µF, 2∥2∥2 µF y cuatro de 3 µF en paralelo."""
    return {
        'Ceq [µF]': _serie_c(_paralelo_c(1, 1), _paralelo_c(2, 2, 2), _paralelo_c(3, 3, 3, 3)),
        'metodo': 'Cada grupo en paralelo (2, 6 y 12 µF) y los tres en serie.',
    }


def problema_6_21():
    """Figura 6.55: escalera de capacitores (µF): 5 en serie, 2 a tierra, 6 en serie, 3 a tierra, 4 y 12 al final."""
    return {
        'Ceq [µF]': _serie_c(5, _paralelo_c(2, _serie_c(6, _paralelo_c(3, _serie_c(4, 12))))),
        'metodo': 'Reducción de la escalera desde el extremo: 3, 6, 3, 5 y 2.5 µF.',
    }


def problema_6_22():
    """Figura 6.56 (µF): los dos vértices izquierdos son el terminal a y los derechos, b.

    Nodos: a–b 40; a–ML 10, 35 y 15; ML–MR 20; MR–b 10, 5 y 15. Planteo: 60, 20 y 30 µF en serie (10 µF), en
    paralelo con 40 µF.
    """
    camino = _serie_c(_paralelo_c(10, 35, 15), 20, _paralelo_c(10, 5, 15))
    return {
        'Ceq [µF]': _paralelo_c(40, camino),
        'metodo': 'Los cables oblicuos unen los vértices con los terminales; quedan grupos en paralelo y en serie.',
        'nota': 'Se leen los lados oblicuos de la figura como cables sin elementos.',
    }


def _tensiones_6_23():
    """Tensiones de los capacitores de la figura 6.57 (V) con 120 V."""
    rama = _serie_c(6, 3)
    abajo = _paralelo_c(2, rama)
    q = _serie_c(4, abajo) * 1e-6 * 120
    v4 = q / 4e-6
    vx = 120 - v4
    q63 = rama * 1e-6 * vx
    return {'4 µF': v4, '2 µF': vx, '6 µF': q63 / 6e-6, '3 µF': q63 / 3e-6}


def problema_6_23():
    """Figura 6.57: 120 V sobre 4 µF en serie con 2 µF ∥ (6 µF serie 3 µF).

    Planteo: Ceq = 2 µF, carga 240 µC; v = q/C en cada capacitor en serie; w = Cv²/2.
    """
    v = _tensiones_6_23()
    capacitancias = {'4 µF': 4e-6, '2 µF': 2e-6, '6 µF': 6e-6, '3 µF': 3e-6}
    resultado = {f'a) v {k} [V]': x for k, x in v.items()}
    resultado.update({f'b) w {k} [mJ]': 0.5 * capacitancias[k] * x**2 * 1e3 for k, x in v.items()})
    resultado['metodo'] = 'Ceq y carga total; la carga se reparte en serie igual y en paralelo según C; w = Cv²/2.'
    return resultado


def _tensiones_6_24():
    """Tensiones de los capacitores de la figura 6.58 (V) con 90 V."""
    z = _serie_c(20, 80)
    y = _paralelo_c(14, z)
    q60 = _serie_c(60, y) * 1e-6 * 90
    vy = 90 - q60 / 60e-6
    q20 = z * 1e-6 * vy
    return {'30 µF': 90.0, '60 µF': q60 / 60e-6, '14 µF': vy, '20 µF': q20 / 20e-6, '80 µF': q20 / 80e-6}


def problema_6_24():
    """Figura 6.58: 90 V sobre 30 µF y sobre 60 µF en serie con 14 µF ∥ (20 µF serie 80 µF).

    Nodos: t–0 30 µF; t–y 60 µF; y–0 14 µF; y–z 20 µF; z–0 80 µF.
    """
    v = _tensiones_6_24()
    resultado = {f'a) v {k} [V]': x for k, x in v.items()}
    resultado.update({f'b) w {k} [mJ]': 0.5 * float(k.split()[0]) * 1e-6 * x**2 * 1e3 for k, x in v.items()})
    resultado['metodo'] = 'Reducción a 20 µF tras el de 30 µF; carga común en serie y divisor capacitivo; w = Cv²/2.'
    return resultado


def problema_6_25():
    """Divisores capacitivos: dos capacitores en serie con una fuente vs, y dos en paralelo con una fuente is.

    Planteo: a) en serie la carga es la misma: q = Ceq·vs con Ceq = C1C2/(C1 + C2), y v1 = q/C1. b) en paralelo la
    tensión es la misma: i_k = C_k dv/dt y dv/dt = is/(C1 + C2).
    """
    return {
        'a) v1': '$v_1=\\dfrac{C_2}{C_1+C_2}v_s$',
        'a) v2': '$v_2=\\dfrac{C_1}{C_1+C_2}v_s$',
        'b) i1': '$i_1=\\dfrac{C_1}{C_1+C_2}i_s$',
        'b) i2': '$i_2=\\dfrac{C_2}{C_1+C_2}i_s$',
        'metodo': 'a) Carga común q = Ceq vs y v = q/C. b) Tensión común: i = C dv/dt con dv/dt = is/(C1 + C2).',
    }


def problema_6_26():
    """Capacitores de 5, 10 y 20 µF en paralelo sobre 150 V."""
    capacitancias = (5e-6, 10e-6, 20e-6)
    total = _paralelo_c(*capacitancias)
    resultado = {'a) C total [µF]': total * 1e6}
    resultado.update({f'b) q {round(c * 1e6)} µF [mC]': c * 150 * 1e3 for c in capacitancias})
    resultado['c) w [J]'] = 0.5 * total * 150**2
    resultado['metodo'] = 'C total = ΣC; q = Cv con 150 V en cada uno; w = C total·v²/2.'
    return resultado


def problema_6_27():
    """Combinaciones serie-paralelo de cuatro capacitores de 4 µF: extremos."""
    return {
        'mínimo [µF]': _serie_c(4, 4, 4, 4),
        'máximo [µF]': _paralelo_c(4, 4, 4, 4),
        'metodo': 'La serie de los cuatro da la mínima (C/4); el paralelo, la máxima (4C).',
    }


RAMAS_6_28 = [('T', 'L', 40.0), ('L', 'B', 10.0), ('T', 'R', 50.0), ('R', 'B', 20.0), ('L', 'R', 30.0)]


def problema_6_28():
    """Figura 6.60: puente de capacitores (µF) T–L 40, L–B 10, T–R 50, R–B 20 y L–R 30; terminales T y B.

    Planteo: el puente no está equilibrado (40/10 ≠ 50/20) y no se reduce serie-paralelo; se resuelve por análisis
    nodal con los capacitores como admitancias jωC.
    """
    return {
        'Ceq [µF]': _red(RAMAS_6_28, 'T', 'B'),
        'metodo': 'Análisis nodal con admitancias proporcionales a C (equivale a una transformación Δ-Y).',
    }


def problema_6_29():
    """Figura 6.61, todos los capacitores iguales a C.

    a) Nodos T, B, X, Y: T–X, T–B, B–X, X–Y, Y–B. Planteo: X–Y–B en serie (C/2) en paralelo con B–X da 1.5C;
    en serie con T–X da 0.6C; más T–B. b) Rombo con los vértices laterales unidos por un cable: 2C en serie con 2C.
    """
    c = 1.0
    xb = _paralelo_c(c, _serie_c(c, c))
    return {
        'a) Ceq/C': _paralelo_c(c, _serie_c(c, xb)),
        'b) Ceq/C': _serie_c(_paralelo_c(c, c), _paralelo_c(c, c)),
        'metodo': 'Reducción serie-paralelo; en b el cable horizontal pone en paralelo los capacitores de cada mitad.',
    }


def corriente_6_30(t):
    """Corriente triangular de la fuente del problema 6.30 (figura 6.62), en amperes."""
    return np.interp(t, [0.0, 1.0, 2.0], [0.0, 60e-3, 0.0])


def tension_6_30(t):
    """vo(t) del problema 6.30 sobre el capacitor de 3 µF, en volts."""
    t = np.asarray(t, dtype=float)
    return 1e4 * np.where(t < 1, t**2, np.where(t < 2, 4 * t - t**2 - 2, 2.0)) * (t > 0)


def problema_6_30():
    """Figura 6.62: fuente de corriente triangular (60 mA de pico en 1 s, 0 en 2 s) sobre 6 µF en serie con 3 µF.

    Planteo: los dos capacitores, descargados, llevan la corriente de la fuente; vo = (1/3 µF)∫₀ᵗ is dτ.
    """
    return {
        'vo(t) [kV]': '$10t^2$ en 0 < t < 1 s; $10(4t-t^2-2)$ en 1 < t < 2 s; 20 en t > 2 s',
        'metodo': 'vo = (1/C)∫₀ᵗ is dτ por tramos sobre el capacitor de 3 µF (la serie lleva la misma corriente).',
    }


def corriente_6_31(t):
    """Corriente de la fuente del problema 6.31 (figura 6.63), en amperes."""
    t = np.asarray(t, dtype=float)
    ma = np.where(t < 1, 20 * t, np.where(t < 3, 20.0, np.where(t < 5, 10 * t - 50, 0.0)))
    return np.where(t > 0, ma, 0.0) * 1e-3


def tension_6_31(t):
    """v(t) del problema 6.31 (6 µF ∥ 4 µF), en volts."""
    t = np.asarray(t, dtype=float)
    kv = np.where(t < 1, t**2, np.where(t < 3, 2 * t - 1, np.where(t < 5, 0.5 * t**2 - 5 * t + 15.5, 3.0)))
    return np.where(t > 0, kv, 0.0) * 1e3


def problema_6_31():
    """Figura 6.63: fuente de corriente sobre 6 µF ∥ 4 µF, descargados.

    La corriente sube de 0 a 20 mA en 1 s, queda en 20 mA hasta 3 s, salta a −20 mA y vuelve en rampa a 0 en
    5 s. Planteo: v = (1/10 µF)∫₀ᵗ is dτ; divisor capacitivo de corriente: i1 = 0.6 is, i2 = 0.4 is.
    """
    return {
        'v(t) [kV]': '$t^2$ en 0 < t < 1 s; $2t-1$ en 1 < t < 3 s; $0.5t^2-5t+15.5$ en 3 < t < 5 s; 3 en t > 5 s',
        'i1(t) [mA]': '$12t$ en 0 < t < 1 s; 12 en 1 < t < 3 s; $6t-30$ en 3 < t < 5 s; 0 después',
        'i2(t) [mA]': '$8t$ en 0 < t < 1 s; 8 en 1 < t < 3 s; $4t-20$ en 3 < t < 5 s; 0 después',
        'metodo': 'Ceq = 10 µF, v = (1/Ceq)∫ is dτ por tramos, y cada corriente es (C/Ceq)·is.',
    }


def tension_6_32(t):
    """(v1, v2) del problema 6.32, en volts."""
    e = np.exp(-2 * np.asarray(t, dtype=float))
    return 1300 - 1250 * e, 270 - 250 * e


def problema_6_32():
    """Figura 6.64: is = 30e^(−2t) mA pasa por 12 µF (v1(0) = 50 V) y luego por 20 µF ∥ 40 µF (v2(0) = 20 V).

    Planteo: cada capacitor integra la corriente que lo recorre: v1 con 12 µF y v2 con 60 µF;
    ∫₀ᵗ 30e^(−2τ) mA dτ = 15(1 − e^(−2t)) mC.
    """
    v1, v2 = tension_6_32(0.5)
    return {
        'a) v1(t) [V]': '$1300-1250e^{-2t}$',
        'a) v2(t) [V]': '$270-250e^{-2t}$',
        'b) w 12 µF [J]': 0.5 * 12e-6 * float(v1) ** 2,
        'b) w 20 µF [J]': 0.5 * 20e-6 * float(v2) ** 2,
        'b) w 40 µF [J]': 0.5 * 40e-6 * float(v2) ** 2,
        'metodo': 'v(t) = v(0) + (1/C)∫₀ᵗ i dτ; el par en paralelo integra con 60 µF; w = Cv²/2 en t = 0.5 s.',
    }


def problema_6_33():
    """Figura 6.65: fuente de 15 V en serie con 5 F hasta a; entre a y b, 3 F ∥ 2 F.

    Planteo: vacío: divisor capacitivo 15·5/(5 + 5); con la fuente en corto, 5 F queda en paralelo con 3 F y 2 F.
    """
    return {
        'VTh [V]': 15 * 5 / (5 + _paralelo_c(3, 2)),
        'CTh [F]': _paralelo_c(5, 3, 2),
        'metodo': 'Divisor capacitivo en vacío; capacitancia vista con la fuente anulada.',
        'nota': 'El equivalente es la fuente de 7.5 V en serie con un capacitor de 10 F (con cargas iniciales nulas).',
    }


# --- Sección 6.4: inductores ---


def problema_6_34():
    """Reactor de 10 mH con i = 6e^(−t/2) A; tensión y potencia en t = 3 s."""
    t = 3.0
    i = 6 * np.exp(-t / 2)
    v = 10e-3 * (-0.5) * i
    return {'v(3 s) [mV]': v * 1e3, 'p(3 s) [mW]': v * i * 1e3, 'metodo': 'v = L di/dt y p = v·i.'}


def problema_6_35():
    """Reactor cuya corriente pasa linealmente de 50 mA a 100 mA en 2 ms, con 160 mV entre sus terminales."""
    return {'L [mH]': 0.160 * 2e-3 / 0.050 * 1e3, 'metodo': 'L = v·Δt/Δi con di/dt constante.'}


def tension_6_36(t):
    """Tensión del reactor de 12 mH del problema 6.36, en volts."""
    return 0.36 * (1 - 2 * t) * np.exp(-2 * t)


def problema_6_36():
    """Reactor de 12 mH con i = 30t·e^(−2t) A para t ≥ 0.

    Planteo: v = L di/dt (regla del producto); p = v·i y w = Li²/2 en t = 1 s.
    """
    i = 30 * np.exp(-2.0)
    return {
        'a) v(t) [V]': '$0.36(1-2t)e^{-2t}$',
        'b) p(1 s) [W]': float(tension_6_36(1.0) * i),
        'c) w(1 s) [J]': 0.5 * 12e-3 * float(i) ** 2,
        'metodo': 'v = L di/dt, p = v·i, w = Li²/2.',
    }


def tension_6_37(t):
    """Tensión del reactor de 12 mH del problema 6.37, en volts."""
    return 4.8 * np.cos(100 * t)


def problema_6_37():
    """Reactor de 12 mH con i = 4 sen 100t A; tensión en 0 < t < π/200 s y energía al final de ese intervalo."""
    return {
        'v(t) [V]': r'$4.8\cos 100t$',
        'w(π/200 s) [J]': 0.5 * 12e-3 * (4 * np.sin(np.pi / 2)) ** 2,
        'metodo': 'v = L di/dt; en t = π/200 s la corriente es máxima (4 A) y w = Li²/2.',
    }


def tension_6_38(t):
    """Tensión del reactor de 40 mH del problema 6.38, en volts (cero para t < 0)."""
    t = np.asarray(t, dtype=float)
    return np.where(t > 0, 0.04 * (1 - 2 * t) * np.exp(-2 * t), 0.0)


def problema_6_38():
    """Reactor de 40 mH sin corriente para t < 0 y con i = t·e^(−2t) A después."""
    return {
        'v(t) [mV]': '0 para t < 0; $40(1-2t)e^{-2t}$ para t > 0',
        'metodo': 'v = L di/dt por tramos (regla del producto).',
    }


def corriente_6_39(t):
    """Corriente del reactor de 200 mH del problema 6.39, en amperes."""
    return 5 * t**3 + 5 * t**2 + 20 * t + 1


def problema_6_39():
    """Reactor de 200 mH con v = 3t² + 2t + 4 V para t > 0 e i(0) = 1 A."""
    return {
        'i(t) [A]': '$5t^3+5t^2+20t+1$',
        'metodo': 'i(t) = i(0) + (1/L)∫₀ᵗ v dτ.',
    }


# Figura 6.66: la corriente sube a 10 A en 2 ms, se mantiene hasta 4 ms y baja a 0 en 6 ms.
T_6_40 = [0.0, 2e-3, 4e-3, 6e-3]
I_6_40 = [0.0, 10.0, 10.0, 0.0]


def problema_6_40():
    """Reactor de 5 mH con la corriente trapezoidal de la figura 6.66 (10 A, 6 ms)."""
    v = [5e-3 * m for m in _pendientes(T_6_40, I_6_40)]
    return {
        'v(1 ms) [V]': v[0],
        'v(3 ms) [V]': v[1],
        'v(5 ms) [V]': v[2],
        'metodo': 'v = L di/dt con la pendiente del tramo de cada instante (±5 A/ms).',
    }


def corriente_6_41(t):
    """Corriente del reactor de 2 H del problema 6.41, en amperes."""
    return 10 * t - 4.7 + 5 * np.exp(-2 * t)


def problema_6_41():
    """Reactor de 2 H con v = 20(1 − e^(−2t)) V e i(0) = 0.3 A; corriente y energía en t = 1 s."""
    i = float(corriente_6_41(1.0))
    return {
        'i(1 s) [A]': i,
        'w(1 s) [J]': 0.5 * 2 * i**2,
        'metodo': 'i(t) = i(0) + (1/L)∫₀ᵗ v dτ = 10t − 4.7 + 5e^(−2t); w = Li²/2.',
    }


def _integra_tramos(t, limites, valores, inicial, factor):
    """Valor inicial + factor·∫₀ᵗ f dτ para f constante por tramos (cero fuera de los límites)."""
    t = np.asarray(t, dtype=float)
    total = np.full_like(t, float(inicial))
    for (t0, t1), y in zip(zip(limites[:-1], limites[1:], strict=True), valores, strict=True):
        total += factor * y * np.clip(t - t0, 0.0, t1 - t0)
    return total


# Figura 6.67: pulsos de 10 V en 0–1 s, 2–3 s y 4–5 s; 0 V entre ellos y después.
T_6_42 = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]
V_6_42 = [10.0, 0.0, 10.0, 0.0, 10.0]


def corriente_6_42(t):
    """Corriente del reactor de 5 H del problema 6.42 (i(0) = −1 A), en amperes."""
    return _integra_tramos(t, T_6_42, V_6_42, -1.0, 1 / 5)


def problema_6_42():
    """Reactor de 5 H con los pulsos de 10 V de la figura 6.67 e i(0) = −1 A.

    Planteo: durante cada pulso la corriente crece 2 A/s; entre pulsos queda constante.
    """
    puntos = '; '.join(f'i({_numero(t)} s) = {_numero(float(corriente_6_42(t)))} A' for t in T_6_42)
    return {
        'i(t)': f'rampas de 2 A/s durante los pulsos y constante entre ellos: {puntos}; 5 A después',
        'metodo': 'i(t) = i(0) + (1/L)∫₀ᵗ v dτ por tramos.',
        'nota': 'Se toma v = 0 después de t = 5 s, donde termina la figura.',
    }


def problema_6_43():
    """Reactor de 80 mH cuya corriente pasa de 0 a 60 mA."""
    return {'w [mJ]': 0.5 * 80e-3 * 0.060**2 * 1e3, 'metodo': 'w = Li²/2 (parte de energía nula).'}


def problema_6_44():
    """Reactor de 100 mH en paralelo con 2 kΩ; la corriente del reactor es 50e^(−400t) mA.

    Planteo: vL = L di/dt; el resistor está entre los mismos nodos, así que vR = vL con la misma referencia.
    """
    return {
        'a) vL(t) [V]': '$-2e^{-400t}$',
        'b) vR(t) [V]': '$-2e^{-400t}$',
        'c) ¿vR + vL = 0?': 'no: vale −4e^(−400t) V; lo que se anula es vL − vR (LTK en el lazo)',
        'd) w(0) [µJ]': 0.5 * 100e-3 * 0.050**2 * 1e6,
        'metodo': 'vL = L di/dt; elementos en paralelo tienen la misma tensión; w = Li²/2.',
        'nota': 'Con vR = −2e^(−400t) V el resistor lleva −1e^(−400t) mA, que no anula la corriente del reactor: '
        'para que el par sea un lazo aislado se necesita otro elemento; el problema sólo pide tensiones.',
    }


def tension_6_45(t):
    """Tensión de la figura 6.68: rampa 0→5 V en 0–1 s, salto a −5 V y rampa a 0 en 2 s."""
    t = np.asarray(t, dtype=float)
    return np.where((t > 0) & (t < 1), 5 * t, np.where((t >= 1) & (t < 2), 5 * t - 10, 0.0))


def corriente_6_45(t):
    """Corriente del reactor de 10 mH del problema 6.45 (i(0) = 0), en amperes."""
    t = np.asarray(t, dtype=float)
    return np.where(t < 0, 0.0, np.where(t < 1, 250 * t**2, np.where(t < 2, 250 * t**2 - 1000 * t + 1000, 0.0)))


def problema_6_45():
    """Reactor de 10 mH con la tensión en diente de sierra de la figura 6.68 (±5 V) e i(0) = 0."""
    return {
        'i(t) [A]': '$250t^2$ en 0 < t < 1; $250t^2-1000t+1000$ en 1 < t < 2; 0 en t > 2',
        'metodo': 'i(t) = (1/L)∫₀ᵗ v dτ por tramos.',
        'nota': 'La figura no da unidades: se toma t en segundos y v en volts.',
    }


def problema_6_46():
    """Figura 6.69 en cd.

    Nodos: fuente de 3 A hacia n1; n1–0 4 Ω; n1–x 2 Ω; x–y 2 F (vC, + en x); y–0 5 Ω; x–0 0.5 H (iL hacia
    abajo). Planteo: el reactor es un corto (x a 0 V) y el capacitor un abierto (sin corriente en el 5 Ω).
    """
    il = 3 * 4 / (4 + 2)
    vc = 0.0
    return {
        'vC [V]': vc,
        'iL [A]': il,
        'wC [J]': 0.5 * 2 * vc**2,
        'wL [J]': 0.5 * 0.5 * il**2,
        'metodo': 'En cd: reactor en corto y capacitor abierto; divisor de corriente entre 4 Ω y 2 Ω.',
    }


def problema_6_47():
    """Figura 6.70 en cd: 5 A sobre 2 Ω y sobre R en paralelo con 160 µF, seguido de 4 mH a tierra.

    Planteo: en cd el reactor pone el nodo x a tierra, vC = v(n1) = 10R/(2 + R) e iL = 10/(2 + R) (la corriente de
    R). Igualando Cv²/2 = Li²/2 queda R² = L/C.
    """
    return {
        'R [Ω]': float(np.sqrt(4e-3 / 160e-6)),
        'metodo': 'En cd vC = R·iL; C(R iL)² = L iL² da R = √(L/C).',
    }


def problema_6_48():
    """Figura 6.71 en cd: 5 mA sobre 30 kΩ, 2 mH hacia un nodo con 6 µF y 20 kΩ."""
    v = 5e-3 * (30e3 * 20e3 / 50e3)
    return {
        'i [mA]': v / 20e3 * 1e3,
        'v [V]': v,
        'metodo': 'Reactor en corto y capacitor abierto: 5 mA sobre 30 kΩ ∥ 20 kΩ; i es la corriente del 20 kΩ.',
    }


# --- Sección 6.5: inductores en serie y en paralelo ---


def problema_6_49():
    """Figura 6.72, todos de 10 mH.

    Nodos: T–M; M–B; M–T (la rama horizontal llega a la bajada que sale de T); T–B bajo esa bajada; T–B a la
    derecha. Planteo: (L ∥ L) + L = 15 mH, en paralelo con los dos reactores T–B.
    """
    lado = _serie_l(_paralelo_l(10, 10), 10)
    return {
        'Leq [mH]': _paralelo_l(lado, 10, 10),
        'metodo': 'Reducción serie-paralelo: 5 + 10 = 15 mH, en paralelo con 10 y 10 mH.',
    }


def problema_6_50():
    """Rama 16 mH + 14 mH en paralelo con la rama 24 mH + 36 mH."""
    return {
        'Leq [mH]': _paralelo_l(_serie_l(16, 14), _serie_l(24, 36)),
        'metodo': 'Ramas serie (suma) y luego en paralelo (producto sobre suma).',
    }


def problema_6_51():
    """Figura 6.73: 10 mH entre a y b, en paralelo con 25 mH en serie con 60 ∥ 20 ∥ 30 mH."""
    return {
        'Leq [mH]': _paralelo_l(10, _serie_l(25, _paralelo_l(60, 20, 30))),
        'metodo': 'El grupo en paralelo vale 10 mH; 25 + 10 = 35 mH en paralelo con 10 mH.',
    }


def problema_6_52():
    """Figura 6.74: entre los terminales, 5 H en paralelo con [10 H ∥ (4 + 6 H)] + 3 H + 7 H."""
    return {
        'Leq [H]': _paralelo_l(5, _serie_l(_paralelo_l(10, _serie_l(4, 6)), 3, 7)),
        'metodo': 'Reducción serie-paralelo: 5 + 10 = 15 H en paralelo con 5 H.',
    }


def problema_6_53():
    """Figura 6.75 (mH).

    Nodos: a–N1 6; N1–N2 8; N2–N3 12; N1–N3 5; N3–N5 4; N3–N4 6; N1–N4 8; N4–N5 8; N4–b 10.
    Planteo: N1–N3 = 5 ∥ 20 = 4; N3–N4 = 6 ∥ 12 = 4; N1–N4 = 8 ∥ 8 = 4; en serie con 6 y 10.
    """
    n1n3 = _paralelo_l(5, _serie_l(8, 12))
    n3n4 = _paralelo_l(6, _serie_l(4, 8))
    return {
        'Leq [mH]': _serie_l(6, _paralelo_l(8, _serie_l(n1n3, n3n4)), 10),
        'metodo': 'Reducción serie-paralelo de los triángulos interiores.',
    }


def problema_6_54():
    """Figura 6.76 (H).

    Nodos: a–P 4; P–Q 10 en paralelo con un cable (queda en corto); Q–b 6; Q–b 12 (diagonal); P–T 9; T–b 3.
    Planteo: el 10 H no interviene; entre P y b quedan 6 ∥ 12 ∥ (9 + 3) = 3 H, en serie con 4 H.
    """
    return {
        'Leq [H]': _serie_l(4, _paralelo_l(6, 12, _serie_l(9, 3))),
        'metodo': 'El 10 H está en corto por el cable paralelo; el resto, serie-paralelo.',
        'nota': 'El cable horizontal bajo el 10 H une sus dos extremos, así que no lleva corriente.',
    }


def problema_6_55():
    """Figura 6.77, todos los reactores iguales a L.

    a) L en serie con un nodo que tiene a tierra 2L (dos en serie) y L ∥ L. b) El marco es un solo nodo F; cada
    terminal tiene dos L hacia F y una L lo une al otro terminal.
    """
    lado = _paralelo_l(_serie_l(1, 1), _paralelo_l(1, 1))
    return {
        'a) Leq/L': _serie_l(1, lado),
        'b) Leq/L': _paralelo_l(1, _serie_l(_paralelo_l(1, 1), _paralelo_l(1, 1))),
        'metodo': 'a) 2L ∥ L/2 = 0.4L, más L. b) L/2 + L/2 por el marco, en paralelo con la L central.',
    }


def problema_6_56():
    """Figura 6.78, todos iguales a L.

    Nodos: los arcos unen tres puntos de cada lado con un terminal (IZQ y DER). IZQ–DER L (arriba); IZQ–ML tres L
    en paralelo; ML–MR L; MR–DER tres L en paralelo. Planteo: L/3 + L + L/3 = 5L/3 en paralelo con L.
    """
    camino = _serie_l(_paralelo_l(1, 1, 1), 1, _paralelo_l(1, 1, 1))
    return {
        'Leq/L': _paralelo_l(1, camino),
        'metodo': 'Los arcos son cables: cada nodo interior queda unido a su terminal por tres L en paralelo.',
    }


def problema_6_57():
    """Figura 6.79: 4 H de a a X (corriente i), 3 H de X a b, y de X a b una fuente 2 di/dt (+ en X) en serie con 5 H.

    Planteo: con derivadas (condiciones iniciales nulas): 3 i3' = 2 i' + 5 i5' e i3 = i − i5 dan i5' = i'/8;
    v_X = 21 i'/8 y v_ab = 4 i' + v_X = (53/8) i'.
    """
    # Incógnitas: i3', i5' con i' = 1: [1, 1] = 1 (LCK) y 3 i3' − 5 i5' = 2 (LTK de la malla X–b).
    i3, _ = np.linalg.solve([[1.0, 1.0], [3.0, -5.0]], [1.0, 2.0])
    return {
        'Leq [H]': 4 + 3 * float(i3),
        'metodo': 'LCK y LTK en derivadas de corriente con di/dt = 1 A/s: Leq es la tensión entre a y b.',
    }


def corriente_6_58(t):
    """Corriente triangular de la figura 6.80 (0 a 2 A, período 2 s, hasta 6 s), en amperes."""
    return np.interp(t, [0, 1, 2, 3, 4, 5, 6], [0, 2, 0, 2, 0, 2, 0])


T_6_58 = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]


def tension_6_58(t):
    """Tensión del reactor de 3 H del problema 6.58, en volts."""
    return _por_tramos(t, T_6_58, [3 * m for m in _pendientes(T_6_58, corriente_6_58(T_6_58))])


def problema_6_58():
    """Reactor de 3 H recorrido por la corriente triangular de la figura 6.80 (0–2 A, pendientes ±2 A/s)."""
    v = [3 * m for m in _pendientes(T_6_58, corriente_6_58(T_6_58))]
    return {
        'v(t) [V]': _tramos(T_6_58, v, 's', 1.0),
        'metodo': 'v = L di/dt con la pendiente de cada tramo.',
    }


def problema_6_59():
    """Divisores inductivos: dos reactores en serie con una fuente vs, y dos en paralelo con una fuente is.

    Planteo: a) en serie la corriente es común: v_k = L_k di/dt con di/dt = vs/(L1 + L2). b) en paralelo la tensión
    es común: i_k = (1/L_k)∫v dτ e is = (1/Leq)∫v dτ con Leq = L1L2/(L1 + L2), con corrientes iniciales nulas.
    """
    return {
        'a) v1': '$v_1=\\dfrac{L_1}{L_1+L_2}v_s$',
        'a) v2': '$v_2=\\dfrac{L_2}{L_1+L_2}v_s$',
        'b) i1': '$i_1=\\dfrac{L_2}{L_1+L_2}i_s$',
        'b) i2': '$i_2=\\dfrac{L_1}{L_1+L_2}i_s$',
        'metodo': 'a) di/dt común. b) Flujo ∫v dτ común: i = (1/L)∫v dτ.',
    }


def corriente_6_60(t):
    """io(t) del reactor de 5 H del problema 6.60, en amperes."""
    return 2.4 - 0.4 * np.exp(-2 * t)


def problema_6_60():
    """Figura 6.82: fuente 4e^(−2t) V en paralelo con 3 H y 5 H; io(0) = 2 A en el de 5 H.

    Planteo: vo es la tensión de la fuente; io = io(0) + (1/5)∫₀ᵗ vo dτ.
    """
    return {
        'vo(t) [V]': '$4e^{-2t}$',
        'io(t) [A]': '$2.4-0.4e^{-2t}$',
        'metodo': 'Tensión impuesta por la fuente; io(t) = io(0) + (1/L)∫₀ᵗ v dτ.',
        'nota': 'La figura dibuja el símbolo de fuente de corriente con un valor en volts; se la toma como fuente de '
        'tensión, que es lo que indica su valor (con una fuente de corriente faltaría la corriente inicial del 3 H).',
    }


def problema_6_61():
    """Figura 6.83: is = 3e^(−t) mA sobre 20 mH (i1, vo) en paralelo con 4 mH + 6 mH (i2).

    Planteo: Leq = 20 ∥ 10 mH; divisor inductivo de corriente con corrientes iniciales repartidas como is(0)
    (i1(0) = 1 mA, i2(0) = 2 mA); vo = Leq dis/dt; w = L i1²/2.
    """
    leq = _paralelo_l(20e-3, _serie_l(4e-3, 6e-3))
    i1 = 10 / 30 * 3e-3 * np.exp(-1.0)
    return {
        'a) Leq [mH]': leq * 1e3,
        'a) i1(t) [mA]': '$e^{-t}$',
        'a) i2(t) [mA]': '$2e^{-t}$',
        'b) vo(t) [µV]': '$-20e^{-t}$',
        'c) w 20 mH (1 s) [nJ]': 0.5 * 20e-3 * float(i1) ** 2 * 1e9,
        'metodo': 'Leq en paralelo, divisor de corriente i1 = is·10/30, vo = Leq dis/dt, w = Li²/2.',
        'nota': 'El divisor supone que las corrientes iniciales siguen la misma proporción (1 mA y 2 mA).',
    }


def corrientes_6_62(t):
    """(i1, i2) del problema 6.62, en amperes."""
    e = np.exp(-3 * np.asarray(t, dtype=float))
    return 0.065 - 0.075 * e, -0.065 - 0.025 * e


def problema_6_62():
    """Figura 6.84: v = 12e^(−3t) mV aplicada a 25 mH en serie con 20 mH (i1) ∥ 60 mH (i2); i1(0) = −10 mA.

    Planteo: el par en paralelo vale 15 mH y recibe 15/40 de v (divisor inductivo, válido sin importar las
    corrientes iniciales); i_k = i_k(0) + (1/L_k)∫₀ᵗ v_p dτ. La corriente total i = (1/40 mH)∫v dτ se toma sin
    término constante: i = −100e^(−3t) mA, así que i(0) = −100 mA e i2(0) = −90 mA.
    """
    i1, i2 = corrientes_6_62(0.0)
    return {
        'a) i2(0) [mA]': float(i2) * 1e3,
        'b) i1(t) [mA]': '$65-75e^{-3t}$',
        'b) i2(t) [mA]': '$-65-25e^{-3t}$',
        'metodo': 'Divisor inductivo de tensión (15/40) e integración en cada reactor.',
        'nota': f'Los datos no fijan i2(0) (i1(0) = {_numero(float(i1) * 1e3)} mA es el único inicial dado): se '
        'supone que la corriente total no tiene parte constante, i(t) = −100e^(−3t) mA.',
    }


def corrientes_6_63(t):
    """(i1, i2) de las fuentes de la figura 6.85, en amperes."""
    t = np.asarray(t, dtype=float)
    i1 = np.interp(t, [0, 3, 6], [0, 3, 0])
    i2 = np.where((t > 0) & (t < 2), 2 * t, np.where((t > 4) & (t < 6), 4 - 2 * (t - 4), 0.0))
    return i1, i2


T_6_63 = [0.0, 2.0, 3.0, 4.0, 6.0]
V_6_63 = [6.0, 2.0, -2.0, -6.0]


def tension_6_63(t):
    """vo(t) del problema 6.63 fuera de los saltos, en volts."""
    return _por_tramos(t, T_6_63, V_6_63)


def problema_6_63():
    """Figura 6.85: dos fuentes de corriente (i1 e i2) que alimentan juntas un reactor de 2 H (vo).

    i1 es un triángulo de 3 A de pico en 3 s; i2 sube a 4 A en 2 s, cae a 0, vale 0 hasta 4 s, salta a 4 A y baja
    a 0 en 6 s. Planteo: el reactor lleva i1 + i2 y vo = 2 d(i1 + i2)/dt.
    """
    return {
        'vo(t) [V]': _tramos(T_6_63, V_6_63, 's', 1.0),
        'impulsos [V·s]': '−8 en t = 2 s; +8 en t = 4 s',
        'metodo': 'vo = L d(i1 + i2)/dt por tramos; los saltos de 4 A dan impulsos de L·Δi = 8 V·s.',
    }


def problema_6_64():
    """Figura 6.86: el reactor de 0.5 H pasa de la red 5 Ω ∥ 6 A (posición A) a la de 12 V con 4 Ω (posición B).

    Planteo: a) en cd el reactor pone en corto el 5 Ω y lleva los 6 A de la fuente, en sentido contrario a i;
    b) la corriente no cambia en t = 0⁺ y la LTK de la malla de 12 V da v = 12 − 4i; c) en cd v = 0.
    """
    i0 = -6.0
    return {
        'a) i [A]': i0,
        'b) v(0⁺) [V]': 12 - 4 * i0,
        'c) v(∞) [V]': 0.0,
        'metodo': 'Reactor en corto en cd; continuidad de su corriente; LTK 12 = 4i + v.',
    }


def corrientes_6_65(t):
    """(i1, i2) de los reactores de 5 H y 20 H del problema 6.65, en amperes."""
    x = 1 - np.exp(-200 * np.asarray(t, dtype=float))
    return 4 - 0.05 / (5 * 200) * x, -2 - 0.05 / (20 * 200) * x


def problema_6_65():
    """Figura 6.87: reactores de 5 H y 20 H, cargados, que se conectan a una caja negra en t = 0.

    Datos: i1(0) = 4 A, i2(0) = −2 A y v = 50e^(−200t) mV en la caja. Planteo: con las referencias de la figura,
    i1 e i2 salen por el terminal + hacia la caja, así que di/dt = −v/L en cada reactor; i = i1 + i2 entra a la
    caja y la energía que recibe es ∫₀^∞ v·i dt.
    """
    w1 = 0.5 * 5 * 4**2
    w2 = 0.5 * 20 * 2**2
    i_inf = 2 - 0.05 / 200 * (1 / 5 + 1 / 20)
    caja = 0.05 * i_inf / 200 + 0.05 * (2 - i_inf) / 400
    return {
        'a) w 5 H [J]': w1,
        'a) w 20 H [J]': w2,
        'b) w caja [mJ]': caja * 1e3,
        'c) i1(t) [A]': '$3.99995+5\\times 10^{-5}e^{-200t}$',
        'c) i2(t) [A]': '$-2.0000125+1.25\\times 10^{-5}e^{-200t}$',
        'd) i(t) [A]': '$1.9999375+6.25\\times 10^{-5}e^{-200t}$',
        'metodo': 'w = Li²/2; i(t) = i(0) − (1/L)∫₀ᵗ v dτ en cada reactor; energía a la caja = ∫₀^∞ v·i dt.',
        'nota': 'La caja recibe sólo unos 0.5 mJ de los 80 J almacenados: la tensión es de milivolts.',
    }


def problema_6_66():
    """Reactor de 20 mH cuya corriente y tensión tienen siempre el mismo módulo; i(0) = 2 A.

    Planteo: L di/dt = ±i da i = 2e^(±50t); se toma la solución que decae (v = −i), la única que no crece sin
    límite sin una fuente que la alimente.
    """
    return {
        'i(t) [A]': '$2e^{-50t}$',
        'metodo': 'Ecuación L di/dt = −i, de primer orden: i = i(0)e^(−t/L).',
        'nota': 'La otra elección de signo (v = i) da i = 2e^(50t) A, que crece sin límite.',
    }


# --- Sección 6.6: aplicaciones (integradores, diferenciadores y computadoras analógicas) ---

NOTA_DISENO = 'Diseño posible, comprobado en la prueba con la netlist {}; hay otros.'


def tension_6_67(t):
    """Salida del integrador del problema 6.67 (vo(0) = 0), en volts."""
    return -0.1 * (1 - np.cos(50 * t))


def problema_6_67():
    """Integrador inversor con R = 50 kΩ y C = 0.04 µF; entrada 10 sen 50t mV.

    Planteo: vo = −(1/RC)∫₀ᵗ vi dτ con RC = 2 ms y vo(0) = 0.
    """
    return {
        'vo(t) [mV]': r'$-100(1-\cos 50t)$',
        'vo(t) con vo(0) = 100 mV [mV]': r'$100\cos 50t$',
        'metodo': 'vo = −(1/RC)∫₀ᵗ vi dτ, con 1/RC = 500 s⁻¹.',
        'nota': 'El enunciado no da vo(0). Con vo(0) = 0 aparece el término constante −100 mV; si el capacitor '
        'comienza con vo(0) = 100 mV, queda sólo la parte alterna, 100 cos 50t mV.',
    }


def problema_6_68():
    """Integrador con R = 50 kΩ y C = 100 µF, entrada de 10 V cd desde t = 0 y saturación en ±12 V."""
    pendiente = -10 / (50e3 * 100e-6)
    return {
        't saturación [s]': -12 / pendiente,
        'metodo': 'vo = −(1/RC)·10·t = −2t V llega a −12 V.',
    }


# Figura 6.88: escalones de 20, 10, −20, −20, −10 y 20 mV de 1 ms cada uno; 0 después.
T_6_69 = [0.0, 1e-3, 2e-3, 4e-3, 5e-3, 6e-3]
VI_6_69 = [20e-3, 10e-3, -20e-3, -10e-3, 20e-3]


def tension_6_69(t):
    """Salida del integrador del problema 6.69 (RC = 4 s, vo(0) = 0), en volts."""
    return _integra_tramos(t, T_6_69, VI_6_69, 0.0, -1 / 4.0)


def problema_6_69():
    """Integrador con R = 4 MΩ y C = 1 µF y la entrada escalonada de la figura 6.88.

    Planteo: con entrada constante en cada tramo la salida es una recta de pendiente −vi/RC.
    """
    # + 0.0 quita el signo de un cero que la suma deja en −1e−19 (6 ms).
    valores = [round(float(tension_6_69(t)) * 1e6, 9) + 0.0 for t in T_6_69]
    puntos = '; '.join(f'{_numero(v)} en {_numero(t * 1e3)} ms' for v, t in zip(valores, T_6_69, strict=True))
    return {
        'vo(t) [µV]': f'rectas que unen {puntos}; 0 después',
        'metodo': 'vo = −(1/RC)∫₀ᵗ vi dτ por tramos, RC = 4 s.',
    }


def problema_6_70():
    """Integrador con un amplificador operacional y resistores de 100 kΩ o menos tal que vo = −50∫vi dt.

    Planteo: integrador inversor con 1/RC = 50 s⁻¹; con R = 100 kΩ, C = 0.2 µF.
    """
    r = 100e3
    return {
        'R [kΩ]': r / 1e3,
        'C [µF]': 1 / (50 * r) * 1e6,
        'metodo': 'Integrador inversor (R en la entrada, C de la salida a la entrada inversora) con RC = 20 ms.',
        'nota': NOTA_DISENO.format('problema-6-70.cir'),
    }


def problema_6_71():
    """Integrador sumador de un solo amplificador con C = 2 µF que da vo = −∫(v1 + 4v2 + 10v3) dt.

    Planteo: vo = −(1/C)∫Σ v_k/R_k dt, así que R_k = 1/(C·peso_k).
    """
    c = 2e-6
    return {
        'R1 [kΩ]': 1 / (c * 1) / 1e3,
        'R2 [kΩ]': 1 / (c * 4) / 1e3,
        'R3 [kΩ]': 1 / (c * 10) / 1e3,
        'metodo': 'Integrador sumador: cada entrada por su resistor a la entrada inversora y C de realimentación.',
        'nota': NOTA_DISENO.format('problema-6-71.cir'),
    }


def problema_6_72():
    """Figura 6.89: 1 V cd sobre dos integradores en cascada (10 kΩ con 2 µF y 20 kΩ con 0.5 µF), desde 0 V.

    Planteo: v1 = −t/(R1C1) = −50t V y vo = −(1/R2C2)∫v1 dt = 2500t² V.
    """
    t = 1.5e-3
    v1_pendiente = -1 / (10e3 * 2e-6)
    return {
        'vo(1.5 ms) [mV]': -1 / (20e3 * 0.5e-6) * v1_pendiente * t**2 / 2 * 1e3,
        'metodo': 'Dos integradores inversores: el primero da una rampa y el segundo una parábola.',
    }


def problema_6_73():
    """Figura 6.90: amplificador no inversor de ganancia 2 (R y R) con un capacitor en su entrada +.

    Nodos: la entrada + está en un nodo con C a tierra, R desde vi y R desde la salida. Planteo: vo = 2vp;
    LCK en p: (vi − vp)/R + (vo − vp)/R = C dvp/dt, y como vo − vp = vp queda vi/R = C dvp/dt.
    """
    return {
        'vo(t)': '$v_o=\\dfrac{2}{RC}\\displaystyle\\int_0^t v_i\\,dt$',
        'metodo': 'Ganancia 2 del no inversor y LCK en la entrada no inversora: la corriente de C es vi/R.',
    }


# Figura 6.91a): triángulo de ±10 V: sube a 10 V en 1 s, baja a −10 V en 3 s y vuelve a 0 en 4 s.
T_6_74 = [0.0, 1.0, 3.0, 4.0]
VI_6_74 = [0.0, 10.0, -10.0, 0.0]


def problema_6_74():
    """Diferenciador de la figura 6.91b) (C = 0.01 µF, R = 20 kΩ) con la entrada triangular de la figura 6.91a)."""
    rc = 20e3 * 0.01e-6
    vo = [-rc * m * 1e3 for m in _pendientes(T_6_74, VI_6_74)]
    return {
        'vo(t) [mV]': _tramos(T_6_74, vo, 's', 1.0),
        'metodo': 'vo = −RC dvi/dt, con RC = 0.2 ms y pendientes de ±10 V/s.',
    }


def problema_6_75():
    """Diferenciador con R = 250 kΩ y C = 10 µF; entrada en rampa de 12 mV/s."""
    return {'vo [mV]': -250e3 * 10e-6 * 12, 'metodo': 'vo = −RC dvi/dt, con RC = 2.5 s.'}


def problema_6_76():
    """Diferenciador con R = 50 kΩ y C = 10 µF; entrada con pendiente +20 V/s (5 ms) y luego −10 V/s (10 ms)."""
    rc = 50e3 * 10e-6
    return {
        'vo(t) [V]': _tramos([0.0, 5e-3, 15e-3], [-rc * 20, -rc * -10]),
        'metodo': 'vo = −RC dvi/dt, con RC = 0.5 s.',
    }


def tension_6_77(t):
    """Salida triangular dada en la figura 6.92b), en volts."""
    return np.interp(t, [0.0, 1.0, 3.0, 4.0], [0.0, 4.0, -4.0, 0.0])


def entrada_6_77(t):
    """vi(t) que produce esa salida con Ri = Rf = 1 MΩ y C = 1 µF, en volts."""
    t = np.asarray(t, dtype=float)
    pendiente = np.where(t < 1, 4.0, np.where(t < 3, -4.0, 4.0))
    return -tension_6_77(t) - pendiente


def problema_6_77():
    """Figura 6.92: integrador con pérdidas (Ri en la entrada, Rf ∥ C de realimentación); se busca la entrada.

    La salida es un triángulo de ±4 V con picos en 1 s y 3 s. Planteo: LCK en la entrada inversora:
    vi/Ri + vo/Rf + C dvo/dt = 0, así que vi = −vo − dvo/dt (RiC = 1 s).
    """
    return {
        'vi(t) [V]': '$-4-4t$ en 0 < t < 1 s; $4t-4$ en 1 < t < 3 s; $12-4t$ en 3 < t < 4 s',
        'metodo': 'vi = −(Ri/Rf)vo − RiC dvo/dt por tramos; hay saltos de 8 V en t = 1 s y t = 3 s.',
    }


def problema_6_78():
    """Computadora analógica para v'' + 2v' + v = 10 sen 2t con v(0) = 2 y v'(0) = 0.

    Diseño (R = 1 MΩ y C = 1 µF salvo indicación): integrador A con entradas 10 sen 2t (1 MΩ), su propia salida x
    (500 kΩ) y la salida z de un inversor (1 MΩ), capacitor descargado: x = −v'; integrador B con entrada x y
    capacitor precargado para que su salida empiece en 2 V: v; inversor de ganancia −1 sobre v: z = −v.
    Así x' = −10 sen 2t − 2x + v, que es la ecuación con x = −v'.
    """
    return {
        'integrador A': 'entradas 10 sen 2t por 1 MΩ, x por 500 kΩ y −v por 1 MΩ; C = 1 µF; x(0) = 0',
        'integrador B': 'entrada x por 1 MΩ; C = 1 µF; salida v con v(0) = 2 V',
        'inversor': '1 MΩ y 1 MΩ: da −v',
        'metodo': "Se despeja la derivada mayor y se integra dos veces; la realimentación de x da el término 2v'.",
        'nota': "El enunciado da la segunda condición inicial como vo(0) = 0; se la toma como v'o(0) = 0. "
        + NOTA_DISENO.format('problema-6-78.cir'),
    }


def problema_6_79():
    """Computadora analógica para y' + 4y = f(t) con y(0) = 1 V.

    Diseño: integrador con entradas f (1 MΩ) y su propia salida w (250 kΩ), C = 1 µF y w(0) = −1 V: w = −y;
    un inversor de ganancia −1 da y. En efecto w' = −f − 4w equivale a y' + 4y = f.
    """
    return {
        'integrador': 'f por 1 MΩ y w por 250 kΩ; C = 1 µF; w(0) = −1 V',
        'inversor': '1 MΩ y 1 MΩ: y = −w',
        'metodo': "y' = f − 4y integrado con realimentación de la salida (peso 4).",
        'nota': 'El enunciado da la condición inicial como v(0); se la toma como y(0). '
        + NOTA_DISENO.format('problema-6-79.cir'),
    }


def problema_6_80():
    """Figura 6.93: dos integradores en cascada (1 MΩ, 1 µF), un inversor (100 kΩ) y un sumador (Rf = 1 MΩ).

    La salida del sumador vuelve a la entrada del primer integrador. Planteo: la salida del primero es −vo' y la
    del inversor vo'; el sumador recibe vo por 500 kΩ (peso 2), vo' por 200 kΩ (peso 5) y −f(t); su salida es
    vo''. Entonces vo'' = −2vo − 5vo' + f.
    """
    return {
        'ecuación': '$\\dfrac{d^2v_o}{dt^2}+5\\dfrac{dv_o}{dt}+2v_o=f(t)$',
        'metodo': 'Se sigue la señal: cada integrador con RC = 1 s cambia el signo e integra; el sumador pondera.',
        'nota': 'La figura une el terminal −f(t) al nodo de suma sin resistor; se lo toma como entrada de peso 1 '
        '(1 MΩ, igual que Rf).',
    }


def problema_6_81():
    """Computadora analógica para v'' + 5v = −2f(t).

    Diseño (C = 1 µF): integrador A con entradas f (500 kΩ) y v (200 kΩ): x = v'; integrador B con entrada x
    (1 MΩ): −v; inversor (1 MΩ, 1 MΩ): v, que vuelve al integrador A.
    """
    return {
        'integrador A': "f por 500 kΩ y v por 200 kΩ; C = 1 µF: da v'",
        'integrador B': "v' por 1 MΩ; C = 1 µF: da −v",
        'inversor': '1 MΩ y 1 MΩ: da v',
        'metodo': "v'' = −2f − 5v integrado dos veces; los pesos 2 y 5 resultan de R = 1/(peso·C).",
        'nota': 'Sin condiciones iniciales dadas, los capacitores parten descargados. '
        + NOTA_DISENO.format('problema-6-81.cir'),
    }


def problema_6_82():
    """Amplificador con vo = 10vs + 2∫vs dt.

    Diseño de un solo amplificador: no inversor con Ri = 100 kΩ de la entrada inversora a tierra y, de la salida a
    esa entrada, Rf = 900 kΩ en serie con C = 5 µF. La corriente vs/Ri recorre Rf y C:
    vo = vs + (Rf/Ri)vs + (1/RiC)∫vs dt.
    """
    ri = 100e3
    return {
        'Ri [kΩ]': ri / 1e3,
        'Rf [kΩ]': 9 * ri / 1e3,
        'C [µF]': 1 / (2 * ri) * 1e6,
        'metodo': 'No inversor con impedancia de realimentación Rf + 1/(sC): 1 + Rf/Ri = 10 y 1/(RiC) = 2.',
        'nota': NOTA_DISENO.format('problema-6-82.cir'),
    }


# --- Problemas de mayor extensión ---


def problema_6_83():
    """Banco de 40 µF y 600 V con capacitores de 10 µF y 300 V.

    Planteo: dos en serie soportan 600 V y valen 5 µF; se necesitan 8 de esas ramas en paralelo.
    """
    rama = _serie_c(10, 10)
    ramas = round(40 / rama)
    return {
        'capacitores': 2 * ramas,
        'C banco [µF]': ramas * rama,
        'conexión': f'{ramas} ramas en paralelo, cada una con 2 capacitores en serie',
        'metodo': 'La serie reparte la tensión (300 V cada uno) y el paralelo suma la capacitancia.',
    }


def problema_6_84():
    """Reactor de 8 mH con i = 5 sen²(πt) mA; potencia y energía en t = 0.5 s.

    Planteo: v = L di/dt = 8 mH·5π sen(2πt) mA/s, p = v·i y w = Li²/2.
    """
    t = 0.5
    i = 5e-3 * np.sin(np.pi * t) ** 2
    v = 8e-3 * 5e-3 * np.pi * np.sin(2 * np.pi * t)
    return {
        'p(t) [µW]': r'$0.2\pi\sin(2\pi t)\sin^2(\pi t)$',
        'p(0.5 s) [W]': float(round(v * i, 15)),
        'w(0.5 s) [nJ]': 0.5 * 8e-3 * float(i) ** 2 * 1e9,
        'metodo': 'v = L di/dt, p = v·i, w = Li²/2; en t = 0.5 s la corriente es máxima y di/dt = 0.',
    }


def problema_6_85():
    """Onda cuadrada de ±5 V (semiperíodo 1 ms) que debe dar una corriente triangular de 0 a 4 A.

    Planteo: una corriente que es la integral de la tensión requiere un reactor: v = L di/dt con di/dt = 4 A/ms.
    """
    return {
        'componente': 'reactor (inductor)',
        'L [mH]': 5 / (4 / 1e-3) * 1e3,
        'metodo': 'v = L di/dt: L = 5 V/(4 A/1 ms).',
    }


def tension_6_86(t):
    """Tensión del modelo del motor (12 Ω en serie con 200 mH) del problema 6.86, en volts."""
    return (0.4 + 20 * t) * np.exp(-10 * t)


def problema_6_86():
    """Motor modelado por 12 Ω en serie con 200 mH, recorrido por i = 2t·e^(−10t) A."""
    return {
        'v(t) [V]': '$(0.4+20t)e^{-10t}$',
        'metodo': 'v = Ri + L di/dt = 24te^(−10t) + 0.4(1 − 10t)e^(−10t).',
    }
