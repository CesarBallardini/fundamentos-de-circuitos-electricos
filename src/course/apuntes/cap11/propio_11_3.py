"""Ejemplo propio 11.3 (sección 11.4): el valor eficaz de una corriente con armónicos.

Datos supuestos: tensión de fase senoidal de 230 V rms a 50 Hz (referencia) y corriente con fundamental de 100 A rms
atrasada 20° y armónicas de orden 3, 5 y 7 de 30, 20 y 10 A rms (fases 40°, −70° y 15°). Componentes de distinta
frecuencia: Irms = √ΣIk²; sólo la fundamental aporta potencia promedio, P = V I1 cos 20°; S = V Irms y fp = P/S.
El pico positivo se busca en una grilla de un período y se refina con la raíz de la derivada (bisección).
Comprobación: los promedios numéricos de i² y de v·i sobre un período.

Resultado de los apuntes: Irms = 106.77 A, THD = 37.4 %, P = 21.61 kW, S = 24.56 kVA, fp = 0.880, pico 190.74 A en
t = 0.174 ms, factor de cresta 1.79.
"""

import math
import sys

import numpy as np

V, F = 230.0, 50.0  # V rms, Hz
ARMONICAS = [(1, 100.0, -20.0), (3, 30.0, 40.0), (5, 20.0, -70.0), (7, 10.0, 15.0)]  # orden, A rms, °


def corriente(t, derivada=False):
    """La corriente i(t) (o su derivada) en A (A/s), con t en segundos."""
    w = 2 * math.pi * F
    total = 0.0 * t
    for k, rms, fase in ARMONICAS:
        arg = k * w * t + math.radians(fase)
        total = total + (-k * w * np.sin(arg) if derivada else np.cos(arg)) * math.sqrt(2) * rms
    return total


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    T = 1 / F
    Irms = math.sqrt(sum(rms**2 for _, rms, _ in ARMONICAS))
    I1 = ARMONICAS[0][1]
    thd = math.sqrt(sum(rms**2 for _, rms, _ in ARMONICAS[1:])) / I1
    P = V * I1 * math.cos(math.radians(20))
    S = V * Irms
    # Pico: máximo de i en la grilla, refinado con la raíz de di/dt entre los puntos vecinos (el mínimo, medio
    # período después, tiene el mismo módulo, porque las armónicas son impares).
    t = np.linspace(0, T, 200_001)
    i = corriente(t)
    n = int(np.argmax(i))
    a, b = t[n - 1], t[n + 1]
    for _ in range(60):
        m = (a + b) / 2
        if np.sign(corriente(m, True)) == np.sign(corriente(a, True)):
            a = m
        else:
            b = m
    t_pico = (a + b) / 2
    pico = abs(float(corriente(t_pico)))
    v = V * math.sqrt(2) * np.cos(2 * math.pi * F * t)
    return {
        'Irms [A]': Irms,
        'THD [%]': 100 * thd,
        'P [kW]': P / 1e3,
        'S [kVA]': S / 1e3,
        'fp': P / S,
        'fp de desplazamiento': math.cos(math.radians(20)),
        'pérdidas respecto de la fundamental': Irms**2 / I1**2,
        'pico [A]': pico,
        't del pico [ms]': 1e3 * t_pico,
        'factor de cresta': pico / Irms,
        'Irms numérico [A]': float(np.sqrt(np.mean(i[:-1] ** 2))),
        'P numérico [kW]': float(np.mean((v * i)[:-1])) / 1e3,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
