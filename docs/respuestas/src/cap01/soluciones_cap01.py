"""Soluciones de los problemas de fin de capítulo del capítulo 1, «Conceptos básicos».

Cada función problema_1_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Las respuestas que son funciones del tiempo se
devuelven como texto (con la fórmula entre signos de dólar, para KaTeX) y, además, como funciones del módulo
(corriente_1_2, carga_1_3, …) que las pruebas comparan con derivadas e integrales numéricas.
"""

import math

import numpy as np
from scipy import constants

TITULO = 'Conceptos básicos'
ARCHIVO = 'cap01-conceptos-basicos'
SECCIONES = {
    '1.3': range(1, 10),
    'Secciones 1.4 y 1.5': range(10, 17),
    '1.6': range(17, 21),
    '1.7': range(21, 32),
    'Mayor extensión': range(32, 40),
}
PROBLEMAS = range(1, 40)

Q_E = constants.e  # carga elemental, en coulombs (la del electrón es −Q_E)
HORA = 3600.0  # segundos en una hora


def _tramo(t, t_quiebres, valores):
    """Pendiente de la curva poligonal (t_quiebres, valores) en el instante t (interior de un tramo)."""
    k = int(np.searchsorted(t_quiebres, t)) - 1
    return (valores[k + 1] - valores[k]) / (t_quiebres[k + 1] - t_quiebres[k])


def _area_hasta(t, t_quiebres, valores):
    """Área bajo la curva poligonal (t_quiebres, valores) entre el primer quiebre y t."""
    t_hasta = [x for x in t_quiebres if x < t] + [t]
    return float(np.trapezoid(np.interp(t_hasta, t_quiebres, valores), t_hasta))


# --- Sección 1.3: carga y corriente ---


def problema_1_1():
    """Carga de un número dado de electrones.

    Datos: 6.482×10¹⁷, 1.24×10¹⁸, 2.46×10¹⁹ y 1.628×10²⁰ electrones. Cada electrón lleva −e, así que q = −n e.
    """
    n = {'a': 6.482e17, 'b': 1.24e18, 'c': 2.46e19, 'd': 1.628e20}
    resultado = {f'{k}) q [C]': -v * Q_E for k, v in n.items()}
    resultado['metodo'] = 'q = −n·e, con e = 1.602×10⁻¹⁹ C.'
    resultado['nota'] = 'El signo negativo es el de la carga del electrón; en módulo son las mismas cifras.'
    return resultado


def corriente_1_2(inciso, t):
    """Corriente i = dq/dt del inciso del problema 1.2, en amperes, derivada a mano."""
    t = np.asarray(t, dtype=float)
    return {
        'a': 3e-3 + 0 * t,
        'b': 16 * t + 4,
        'c': (-3 * np.exp(-t) + 10 * np.exp(-2 * t)) * 1e-9,
        'd': 1200 * np.pi * np.cos(120 * np.pi * t) * 1e-12,
        'e': -np.exp(-4 * t) * (80 * np.cos(50 * t) + 1000 * np.sin(50 * t)) * 1e-6,
    }[inciso]


def problema_1_2():
    """Corriente a partir de la carga q(t) en cinco casos.

    Datos: a) q = 3t + 8 mC; b) q = 8t² + 4t − 2 C; c) q = 3e^−t − 5e^−2t nC; d) q = 10 sen 120πt pC;
    e) q = 20 e^−4t cos 50t μC. Planteo: i = dq/dt, término a término.
    """
    return {
        'a) i [mA]': '3',
        'b) i [A]': '$16t+4$',
        'c) i [nA]': '$-3e^{-t}+10e^{-2t}$',
        'd) i [nA]': r'$1.2\pi\cos(120\pi t)$',
        'e) i [μA]': r'$-e^{-4t}\,(80\cos 50t+1000\sin 50t)$',
        'metodo': 'i = dq/dt, derivando cada expresión (regla del producto en e).',
    }


def carga_1_3(inciso, t):
    """Carga q(t) del inciso del problema 1.3, en coulombs, integrada a mano con su condición inicial."""
    t = np.asarray(t, dtype=float)
    return {
        'a': 3 * t + 1,
        'b': (t**2 + 5 * t) * 1e-3,
        'c': (2 * np.sin(10 * t + np.pi / 6) + 1) * 1e-6,
        'd': 0.16 - np.exp(-30 * t) * (0.16 * np.cos(40 * t) + 0.12 * np.sin(40 * t)),
    }[inciso]


def problema_1_3():
    """Carga a partir de la corriente i(t) y de la carga inicial, en cuatro casos.

    Datos: a) i = 3 A, q(0) = 1 C; b) i = 2t + 5 mA, q(0) = 0; c) i = 20 cos(10t + π/6) μA, q(0) = 2 μC;
    d) i = 10 e^−30t sen 40t A, q(0) = 0. Planteo: q(t) = q(0) + ∫₀ᵗ i dτ; en d se usa
    ∫ e^{aτ} sen bτ dτ = e^{aτ}(a sen bτ − b cos bτ)/(a² + b²).
    """
    return {
        'a) q [C]': '$3t+1$',
        'b) q [mC]': '$t^2+5t$',
        'c) q [μC]': r'$2\sin(10t+\pi/6)+1$',
        'd) q [C]': r'$0.16-e^{-30t}\,(0.16\cos 40t+0.12\sin 40t)$',
        'metodo': 'q(t) = q(0) + ∫₀ᵗ i dτ.',
        'nota': 'En a la condición inicial impresa como «a(0) = 1 C» se toma como q(0) = 1 C.',
    }


def problema_1_4():
    """Carga que pasa en 20 s con una corriente constante de 3.2 A."""
    return {'q [C]': 3.2 * 20.0, 'metodo': 'q = I·t con corriente constante.'}


def problema_1_5():
    """Carga transferida entre 0 y 10 s con i(t) = t/2 A (rampa)."""
    return {'q [C]': 10.0**2 / 4, 'metodo': 'q = ∫₀¹⁰ (t/2) dt = t²/4 evaluada en 10 s.'}


# Figura 1.23: la carga sube en rampa hasta 80 mC en 2 ms, se mantiene hasta 8 ms y baja a cero en 12 ms.
T_1_6 = [0.0, 2e-3, 8e-3, 12e-3]
Q_1_6 = [0.0, 80e-3, 80e-3, 0.0]


def problema_1_6():
    """Corriente en 1, 6 y 10 ms a partir de una carga trapezoidal (figura 1.23).

    Datos: q sube linealmente de 0 a 80 mC entre 0 y 2 ms, queda en 80 mC hasta 8 ms y baja linealmente a 0 en
    12 ms. Planteo: i = dq/dt es la pendiente del tramo que contiene cada instante.
    """
    return {
        'a) i(1 ms) [A]': _tramo(1e-3, T_1_6, Q_1_6),
        'b) i(6 ms) [A]': _tramo(6e-3, T_1_6, Q_1_6),
        'c) i(10 ms) [A]': _tramo(10e-3, T_1_6, Q_1_6),
        'metodo': 'i = dq/dt: pendiente de cada tramo recto de q(t).',
    }


# Figura 1.24: carga triangular (en C) en función de t (en s).
T_1_7 = [0.0, 2.0, 6.0, 8.0]
Q_1_7 = [0.0, 50.0, -50.0, 0.0]


def problema_1_7():
    """Corriente correspondiente a una carga triangular (figura 1.24).

    Datos: q sube de 0 a 50 C entre 0 y 2 s, baja a −50 C en 6 s y vuelve a 0 en 8 s. Planteo: la corriente es la
    pendiente de cada tramo, así que es constante por tramos (una onda cuadrada).
    """
    pendientes = np.diff(Q_1_7) / np.diff(T_1_7)
    tramos = ', '.join(
        f'{p:g} A en {a:g} < t < {b:g} s' for p, a, b in zip(pendientes, T_1_7[:-1], T_1_7[1:], strict=True)
    )
    return {
        'i(t)': tramos,
        'metodo': 'i = dq/dt: pendiente de cada tramo recto de q(t).',
        'nota': 'El problema pide el gráfico; se da la corriente constante de cada tramo, que lo define.',
    }


# Figura 1.25: corriente en rampa hasta 10 mA en 1 ms, constante hasta 2 ms y luego nula.
T_1_8 = [0.0, 1e-3, 2e-3]
I_1_8 = [0.0, 10e-3, 10e-3]


def problema_1_8():
    """Carga total que pasa con una corriente en rampa y meseta (figura 1.25).

    Datos: i sube linealmente de 0 a 10 mA en 1 ms, se mantiene en 10 mA hasta 2 ms y luego cae a cero.
    Planteo: q es el área bajo i(t).
    """
    return {'q [μC]': _area_hasta(2e-3, T_1_8, I_1_8) * 1e6, 'metodo': 'q = ∫ i dt, área bajo la curva i(t).'}


# Figura 1.26: corriente (en A) en función de t (en s).
T_1_9 = [0.0, 1.0, 2.0, 4.0, 5.0]
I_1_9 = [10.0, 10.0, 5.0, 5.0, 0.0]


def problema_1_9():
    """Carga acumulada en 1, 3 y 5 s con la corriente de la figura 1.26.

    Datos: i = 10 A entre 0 y 1 s, baja linealmente a 5 A en 2 s, queda en 5 A hasta 4 s y baja a 0 en 5 s.
    Planteo: q(t) = ∫₀ᵗ i dτ, el área bajo la curva hasta cada instante.
    """
    return {
        'a) q(1 s) [C]': _area_hasta(1.0, T_1_9, I_1_9),
        'b) q(3 s) [C]': _area_hasta(3.0, T_1_9, I_1_9),
        'c) q(5 s) [C]': _area_hasta(5.0, T_1_9, I_1_9),
        'metodo': 'q = ∫₀ᵗ i dτ por áreas de trapecios bajo i(t).',
    }


# --- Secciones 1.4 y 1.5: tensión, potencia y energía ---


def problema_1_10():
    """Carga que deposita un rayo de 8 kA que dura 15 μs."""
    return {'q [C]': 8e3 * 15e-6, 'metodo': 'q = I·t con corriente constante.'}


def problema_1_11():
    """Carga y energía de una batería de 1.2 V que entrega 85 mA durante 12 h."""
    q = 85e-3 * 12 * HORA
    return {'q [C]': q, 'W [J]': 1.2 * q, 'metodo': 'q = I·t; W = V·q con tensión y corriente constantes.'}


def carga_1_12(t):
    """Carga acumulada q(t) del problema 1.12, en coulombs, integrada a mano tramo por tramo."""
    t = np.asarray(t, dtype=float)
    return np.piecewise(
        t,
        [t < 6, (t >= 6) & (t < 10), (t >= 10) & (t < 15), t >= 15],
        [lambda x: 1.5 * x**2, lambda x: 54 + 18 * (x - 6), lambda x: 126 - 12 * (x - 10), 66.0],
    )


def problema_1_12():
    """Carga acumulada con una corriente definida por tramos, entre 0 y 20 s.

    Datos: i = 3t A entre 0 y 6 s, 18 A entre 6 y 10 s, −12 A entre 10 y 15 s y 0 después; la carga parte de
    cero. Planteo: q(t) = ∫₀ᵗ i dτ tramo por tramo, sumando la carga al final de cada tramo anterior.
    """
    return {
        'q(t)': r'$1.5t^2$ C en 0–6 s, $54+18(t-6)$ C en 6–10 s, $126-12(t-10)$ C en 10–15 s, 66 C en 15–20 s',
        'q(6 s) [C]': float(carga_1_12(6.0)),
        'q(10 s) [C]': float(carga_1_12(10.0)),
        'q(15 s) [C]': float(carga_1_12(15.0)),
        'metodo': 'q(t) = ∫₀ᵗ i dτ por tramos: parábola, rectas y constante.',
        'nota': 'El problema pide el gráfico; se da q(t) por tramos y sus valores en los quiebres, que lo definen.',
    }


def potencia_1_13(t):
    """Potencia p = v·i del problema 1.13, en watts: 0.2π sen 8πt."""
    return 0.2 * np.pi * np.sin(8 * np.pi * np.asarray(t, dtype=float))


def problema_1_13():
    """Potencia y energía de un elemento con carga y tensión senoidales.

    Datos: q = 10 sen 4πt mC entra por el terminal positivo y v = 10 sen 4πt V. Planteo: i = dq/dt =
    40π cos 4πt mA, p = v·i = 0.2π sen 8πt W y W = ∫ p dt.
    """
    energia = 0.2 * np.pi / (8 * np.pi) * (1 - math.cos(8 * np.pi * 0.6))
    return {
        'a) p(0.3 s) [W]': float(potencia_1_13(0.3)),
        'b) W [mJ]': energia * 1e3,
        'metodo': 'i = dq/dt; p = v·i = 0.2π sen 8πt W; W = ∫₀^0.6 p dt en forma cerrada.',
    }


def problema_1_14():
    """Carga hasta 1 s y potencia en 1 s de un dispositivo con v e i dadas.

    Datos: v = 5 cos 2t V, i = 10(1 − e^−0.5t) A. Planteo: q = ∫₀¹ i dt = 10[t + 2e^−0.5t]₀¹ y p = v·i en t = 1 s.
    """
    q = 10 * (1 + 2 * math.exp(-0.5) - 2)
    p = 5 * math.cos(2.0) * 10 * (1 - math.exp(-0.5))
    return {
        'a) q [C]': q,
        'b) p(1 s) [W]': p,
        'metodo': 'q = ∫₀¹ i dt en forma cerrada; p = v·i.',
        'nota': 'Se toma q como la carga que pasó entre 0 y 1 s. La potencia absorbida es negativa: en ese instante '
        'el dispositivo entrega potencia.',
    }


def problema_1_15():
    """Carga, potencia y energía con i = 3e^−2t A y v = 5 di/dt V.

    Planteo: q = ∫₀² i dt; v = −30e^−2t V, p = v·i = −90e^−4t W y W = ∫₀³ p dt.
    """
    return {
        'a) q [C]': 1.5 * (1 - math.exp(-4.0)),
        'b) p(t) [W]': '$-90e^{-4t}$',
        'c) W [J]': -22.5 * (1 - math.exp(-12.0)),
        'metodo': 'v = 5 di/dt; p = v·i; q y W integrando exponenciales en forma cerrada.',
        'nota': 'La potencia y la energía absorbidas son negativas: el dispositivo entrega energía.',
    }


# Figura 1.27: corriente triangular (en A) y tensión escalonada (en V), en función de t (en s).
T_1_16 = [0.0, 2.0, 4.0]
I_1_16 = [0.0, 60e-3, 0.0]


def tension_1_16(t):
    """Tensión de la figura 1.27, en volts: 5 V entre 0 y 2 s, −5 V entre 2 y 4 s, 0 después."""
    t = np.asarray(t, dtype=float)
    return np.where(t < 2, 5.0, np.where(t < 4, -5.0, 0.0))


def potencia_1_16(t):
    """Potencia p = v·i del problema 1.16, en watts, por tramos: 0.15t y 0.15t − 0.6."""
    t = np.asarray(t, dtype=float)
    return np.piecewise(t, [t < 2, (t >= 2) & (t < 4), t >= 4], [lambda x: 0.15 * x, lambda x: 0.15 * x - 0.6, 0.0])


def problema_1_16():
    """Potencia y energía con la corriente triangular y la tensión escalonada de la figura 1.27.

    Datos: i sube linealmente de 0 a 60 mA en 2 s y baja a 0 en 4 s; v = 5 V hasta 2 s y −5 V de 2 a 4 s.
    Planteo: p = v·i por tramos; W es el área bajo p(t).
    """
    w_0_2 = 150 * 2**2 / 2  # mJ, área del triángulo de 0 a 2 s
    w_2_4 = 150 * (4**2 - 2**2) / 2 - 600 * (4 - 2)  # mJ, ∫₂⁴ (150t − 600) dt
    return {
        'a) p(t)': '$150t$ mW en 0–2 s, $150t-600$ mW en 2–4 s, 0 después',
        'W de 0 a 2 s [mJ]': w_0_2,
        'W de 2 a 4 s [mJ]': w_2_4,
        'b) W [mJ]': w_0_2 + w_2_4,
        'metodo': 'p = v·i por tramos; W = ∫₀⁴ p dt por tramos.',
        'nota': 'La potencia salta de 300 mW a −300 mW en 2 s; las dos áreas se cancelan, así que la energía neta '
        'absorbida en 0–4 s es nula.',
    }


# --- Sección 1.6: elementos de circuito ---


def problema_1_17():
    """Potencia del elemento 3 en un circuito de cinco elementos (figura 1.28).

    Datos: potencias absorbidas p1 = −250 W, p2 = 60 W, p4 = 45 W, p5 = 30 W. Planteo: en un circuito aislado la
    suma de las potencias absorbidas es cero, p1 + p2 + p3 + p4 + p5 = 0.
    """
    p = {'p1': -250.0, 'p2': 60.0, 'p4': 45.0, 'p5': 30.0}
    return {
        'p3 [W]': -sum(p.values()),
        'metodo': 'Conservación de la potencia: Σ p = 0.',
        'nota': 'Se toman los datos como potencias absorbidas (convención pasiva): p3 > 0, el elemento 3 la recibe.',
    }


def problema_1_18():
    """Potencia absorbida por cada elemento del circuito de la figura 1.29.

    Nodos: 0 (abajo), a, b, c. Fuente de 30 V entre a y 0 (+ en a) por la que salen I = 10 A hacia el elemento 2.
    Elemento 2 de a a b (10 V, + en a, 10 A de a a b); elemento 3 entre b y 0 (20 V, + en b, 14 A hacia abajo);
    elemento 4 de b a c (8 V, + en b) con 4 A que van de c a b; fuente dependiente de corriente 0.4I entre 0 y c
    (empuja la corriente hacia c, 12 V con + en c). Planteo: p = v·i con la corriente entrando por el +.
    """
    corriente = 10.0
    p = {
        'p1 [W]': 30.0 * -corriente,  # la corriente sale por el +
        'p2 [W]': 10.0 * corriente,
        'p3 [W]': 20.0 * 14.0,
        'p4 [W]': 8.0 * -4.0,  # los 4 A entran por el −
        'p5 [W]': 12.0 * -(0.4 * corriente),  # 0.4I = 4 A salen por el +
    }
    return {**p, 'metodo': 'Convención pasiva: p = v·i, negativa si la corriente entra por el terminal −.'}


def problema_1_19():
    """Corriente I de la rama derecha de la red de la figura 1.30.

    Nodos: el de arriba y 0. Fuente de 4 A que sube (tensión 9 V, + arriba); elemento central con 1 A hacia abajo y
    9 V; rama derecha con I hacia abajo por un elemento de 3 V (+ arriba) en serie con una fuente de 6 V (+ arriba).
    Planteo: LCK en el nodo de arriba.
    """
    return {'I [A]': 4.0 - 1.0, 'metodo': 'LCK en el nodo superior: 4 = 1 + I.'}


def problema_1_20():
    """Tensión Vo del circuito de la figura 1.31.

    Nodos: 0, A, B, C. Fuente de 30 V entre A y 0 (+ en A); elemento de 12 V de A a B (+ en A); elemento Vo entre
    B y 0 (+ en B, 3 A hacia abajo); dos elementos de 28 V en paralelo de B a C (+ en B), con Io = 2 A y 1 A;
    fuente de tensión dependiente 5Io entre C y 0 con el − en C. Planteo: LTK en la malla de la izquierda.
    """
    io = 2.0
    v_c = -5 * io  # la fuente dependiente tiene el − arriba
    return {
        'Vo [V]': 30.0 - 12.0,
        'V(C) [V]': v_c,
        'metodo': 'LTK en la malla izquierda: 30 = 12 + Vo.',
    }


# --- Sección 1.7: aplicaciones ---


def _kwh(potencia_w, horas):
    """Energía en kWh de una potencia constante (en W) durante un tiempo (en h)."""
    return potencia_w * horas / 1000.0


def problema_1_21():
    """Carga y número de electrones que pasan en un día por una lámpara de 60 W a 120 V."""
    corriente = 60.0 / 120.0
    q = corriente * 24 * HORA
    return {
        'I [A]': corriente,
        'q [C]': q,
        'electrones': q / Q_E,
        'metodo': 'I = P/V; q = I·t; n = q/e.',
    }


def problema_1_22():
    """Carga que deposita en un avión un rayo de 30 kA que dura 2 ms."""
    return {'q [C]': 30e3 * 2e-3, 'metodo': 'q = I·t con corriente constante.'}


def problema_1_23():
    """Costo de usar 15 min por día, durante 30 días, un calentador de 1.8 kW a 10 centavos el kWh."""
    energia = _kwh(1800.0, 15 / 60) * 30
    return {'W [kWh]': energia, 'costo [dólares]': energia * 0.10, 'metodo': 'W = P·t; costo = W·tarifa.'}


def problema_1_24():
    """Costo de una lámpara de 40 W encendida un día entero a 8.5 centavos el kWh."""
    energia = _kwh(40.0, 24.0)
    return {'W [kWh]': energia, 'costo [centavos]': energia * 8.5, 'metodo': 'W = P·t; costo = W·tarifa.'}


def problema_1_25():
    """Costo de usar 4 min por día, durante 30 días, un tostador de 1.2 kW a 9 centavos el kWh."""
    energia = _kwh(1200.0, 4 / 60) * 30
    return {'W [kWh]': energia, 'costo [centavos]': energia * 9.0, 'metodo': 'W = P·t; costo = W·tarifa.'}


def problema_1_26():
    """Corriente, potencia y energía de una batería de 0.8 Ah y 6 V que dura 10 h."""
    corriente = 0.8 / 10.0
    potencia = 6.0 * corriente
    return {
        'a) I [A]': corriente,
        'b) P [W]': potencia,
        'c) W [kWh]': _kwh(potencia, 10.0),
        'metodo': 'I = capacidad/tiempo; P = V·I; W = P·t.',
        'nota': 'El «ciclo de vida» de 10 h se toma como el tiempo en que se descarga por completo a corriente '
        'constante.',
    }


def problema_1_27():
    """Carga, energía y costo de cargar una batería con 3 A durante 4 h, con v = 10 + t/2 V (t en horas).

    Planteo: q = I·t; W = ∫₀⁴ v·I dt = 3[10t + t²/4]₀⁴ Wh; costo = W·tarifa (9 centavos el kWh).
    """
    q = 3.0 * 4 * HORA
    energia_wh = 3.0 * (10 * 4 + 4**2 / 4)
    return {
        'a) q [C]': q,
        'b) W [kJ]': energia_wh * HORA / 1e3,
        'c) costo [centavos]': energia_wh / 1e3 * 9.0,
        'metodo': 'q = I·t; W = ∫ v·I dt con v lineal en t; costo = W·tarifa.',
    }


def problema_1_28():
    """Corriente y costo anual de una lámpara de 30 W a 120 V encendida todo el año a 12 centavos el kWh."""
    energia = _kwh(30.0, 365 * 24.0)
    return {
        'a) I [A]': 30.0 / 120.0,
        'W [kWh]': energia,
        'b) costo [dólares]': energia * 0.12,
        'metodo': 'I = P/V; W = P·t; costo = W·tarifa.',
        'nota': 'Se toma un año de 365 días.',
    }


def problema_1_29():
    """Costo de una comida en una cocina con cuatro hornallas de 1.2 kW y un horno de 1.8 kW.

    Datos: hornallas durante 20, 40, 15 y 45 min, horno durante 30 min; tarifa de 12 centavos el kWh.
    """
    energia = _kwh(1200.0, (20 + 40 + 15 + 45) / 60) + _kwh(1800.0, 30 / 60)
    return {'W [kWh]': energia, 'costo [centavos]': energia * 12.0, 'metodo': 'W = Σ P·t; costo = W·tarifa.'}


def problema_1_30():
    """Factura mensual con cargo fijo y tarifa escalonada para 1218 kWh.

    Datos: cargo fijo de 6 dólares, los primeros 250 kWh a 0.02 dólares y el resto a 0.07 dólares el kWh.
    """
    consumo = 1218.0
    costo = 6.0 + 0.02 * min(consumo, 250.0) + 0.07 * max(consumo - 250.0, 0.0)
    return {'costo [dólares]': costo, 'metodo': 'Cargo fijo más cada escalón por su tarifa.'}


def problema_1_31():
    """Costo anual de una computadora de 120 W (4 h/día) y una lámpara de 60 W (8 h/día) a 0.12 dólares el kWh."""
    energia = (_kwh(120.0, 4.0) + _kwh(60.0, 8.0)) * 365
    return {
        'W [kWh]': energia,
        'costo [dólares]': energia * 0.12,
        'metodo': 'W = Σ P·t por día, por 365 días; costo = W·tarifa.',
        'nota': 'Se toma un año de 365 días.',
    }


# --- Problemas de mayor extensión ---


def problema_1_32():
    """Tiempo que tardan 15 C en pasar por un cable con 20 μA."""
    t = 15.0 / 20e-6
    return {'t [s]': t, 't [h]': t / HORA, 't [días]': t / (24 * HORA), 'metodo': 't = q/I.'}


def problema_1_33():
    """Carga de un rayo de 2 kA que dura 3 ms."""
    return {'q [C]': 2e3 * 3e-3, 'metodo': 'q = I·t con corriente constante.'}


# Figura 1.32: potencia (en W) de un hogar por tramos horarios, de medianoche a medianoche (t en horas).
T_1_34 = [0.0, 6.0, 8.0, 18.0, 22.0, 24.0]
P_1_34 = [200.0, 800.0, 200.0, 1200.0, 200.0]


def problema_1_34():
    """Energía diaria y potencia media de un hogar con el consumo escalonado de la figura 1.32.

    Datos: 200 W todo el día, salvo 800 W de 6 a 8 h y 1200 W de 18 a 22 h. Planteo: W = Σ P·Δt y
    P media = W/24 h.
    """
    energia = float(np.dot(P_1_34, np.diff(T_1_34))) / 1000.0
    return {
        'a) W [kWh]': energia,
        'b) P media [W]': energia * 1000.0 / 24.0,
        'metodo': 'W = Σ P·Δt sobre los escalones; P media = W/24 h.',
        'nota': 'Los escalones se leen del eje horario de la figura: 6–8 de la mañana y 6–10 de la noche. '
        '«Potencia promedio por hora» se toma como la potencia media del día.',
    }


# Figura 1.33: potencia (en MW) de una planta en tramos de 5 min entre las 8:00 y las 8:30.
P_1_35 = [5.0, 4.0, 3.0, 8.0, 4.0, 4.0]


def problema_1_35():
    """Energía que toma una planta entre las 8:00 y las 8:30 con la potencia escalonada de la figura 1.33.

    Datos: 5 MW de 8:00 a 8:05, 4 MW hasta 8:10, 3 MW hasta 8:15, 8 MW hasta 8:20 y 4 MW hasta 8:30.
    """
    return {
        'W [MWh]': sum(P_1_35) * 5 / 60,
        'metodo': 'W = Σ P·Δt con escalones de 5 min = 1/12 h.',
        'nota': 'Las marcas 8.05, 8.10, … del eje se leen como horas y minutos (8:05, 8:10, …).',
    }


def problema_1_36():
    """Corriente para descargar en 40 h una batería de 160 Ah y duración de la descarga a 1 mA."""
    horas = 160.0 / 1e-3
    return {
        'a) I [A]': 160.0 / 40.0,
        'b) t [días]': horas / 24.0,
        'metodo': 'I = capacidad/t; t = capacidad/I.',
        'nota': 'Se supone que toda la capacidad nominal se entrega a cualquier corriente.',
    }


def problema_1_37():
    """Energía para cargar 40 Ah en una batería de 12 V."""
    return {'W [J]': 12.0 * 40.0 * HORA, 'metodo': 'W = V·q con q = 40 Ah = 144 000 C.'}


def problema_1_38():
    """Energía que entrega un motor de 10 hp en 30 min (1 hp = 746 W)."""
    energia = 10 * 746.0 * 30 * 60
    return {'W [MJ]': energia / 1e6, 'W [kWh]': energia / (1000 * HORA), 'metodo': 'W = P·t.'}


def problema_1_39():
    """Costo de un televisor de 600 W encendido 4 h a 10 centavos el kWh."""
    energia = _kwh(600.0, 4.0)
    return {'W [kWh]': energia, 'costo [centavos]': energia * 10.0, 'metodo': 'W = P·t; costo = W·tarifa.'}
