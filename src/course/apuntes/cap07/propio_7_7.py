"""Ejemplo propio 7.7: la componente de cd de una corriente de cortocircuito.

Barra de 13.2 kV, 50 Hz, con 10 kA eficaces de cortocircuito trifásico y X/R elegida para que τ = L/R = 45 ms; la
falla ocurre en el cruce por cero de la tensión de fase (α = 0), con corriente previa despreciable.

Planteo: R = Z/√(1 + (X/R)²), L = τR; i = Im[sen(ωt − θ) + sen θ · e^(−t/τ)], con Im = Vm/Z y θ = arctan(X/R). El
pico se busca donde di/dt = 0 durante el primer medio ciclo (una grilla para acotarlo y el método de Brent para
afinarlo); κ = pico/Im se compara con la fórmula de la IEC 60909, 1.02 + 0.98e^(−3R/X).

Resultados de los apuntes: R = 0.0538 Ω, L = 2.42 mH, Im = 14.14 kA, θ = 85.95°, componente de cd inicial 14.11 kA;
pico de 25.52 kA a los 9.59 ms (κ = 1.804; la IEC da 1.813); a los 50 ms la componente de cd vale 4.64 kA; i = 18.75,
−10.39 y −12.58 kA a los 50, 60 y 100 ms.
"""

import math
import sys

import numpy as np
from scipy.optimize import brentq


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    f, tau = 50.0, 45e-3
    w = 2.0 * math.pi * f
    V_fase = 13.2e3 / math.sqrt(3.0)
    Z = V_fase / 10e3
    X_R = w * tau
    R = Z / math.sqrt(1.0 + X_R**2)
    Vm = math.sqrt(2.0) * V_fase
    Im = Vm / Z
    theta = math.atan(X_R)

    def i(t):
        return Im * (np.sin(w * t - theta) + math.sin(theta) * np.exp(-t / tau))

    def di(t):
        return Im * (w * math.cos(w * t - theta) - math.sin(theta) / tau * math.exp(-t / tau))

    t = np.linspace(1e-3, 10e-3 + 1e-3, 10_001)  # el primer medio ciclo después del cruce inicial
    k = int(np.argmax(i(t)))
    t_pico = brentq(di, t[k - 1], t[k + 1])
    pico = float(i(t_pico))
    return {
        'R [Ω]': R,
        'L [mH]': tau * R * 1e3,
        'Im [kA]': Im / 1e3,
        'θ [°]': math.degrees(theta),
        'cd inicial [kA]': Im * math.sin(theta) / 1e3,
        'i pico [kA]': pico / 1e3,
        't pico [ms]': t_pico * 1e3,
        'κ': pico / Im,
        'κ de la IEC 60909': 1.02 + 0.98 * math.exp(-3.0 / X_R),
        'cd a 50 ms [kA]': Im * math.sin(theta) * math.exp(-50e-3 / tau) / 1e3,
        'i(50 ms) [kA]': float(i(50e-3)) / 1e3,
        'i(60 ms) [kA]': float(i(60e-3)) / 1e3,
        'i(100 ms) [kA]': float(i(100e-3)) / 1e3,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
