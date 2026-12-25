"""Problema de práctica 11.12 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 477): carga dada por su potencia reactiva.

La carga Z = 250∠−75° Ω recibe 10 kVAR; como es capacitiva, su potencia reactiva absorbida es Q = −10 kVAR. El ángulo
de S es el de Z: fp = cos 75° adelantado, |S| = |Q|/sen 75°; de |S| = Vrms²/|Z| sale la tensión eficaz, y el pico es
√2 veces. Comprobación: Vrms²/Z* = S, con Q = −10 kVAR.

Respuesta del libro: fp = 0.2588 adelantado, S = 10.35 kVA, Vm = 2.275 kV.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Z = cmath.rect(250, math.radians(-75))  # Ω
    Q = -10e3  # VAR: la carga capacitiva absorbe Q < 0
    theta = cmath.phase(Z)
    S_mod = Q / math.sin(theta)
    Vrms = math.sqrt(S_mod * abs(Z))
    S = Vrms**2 / Z.conjugate()
    return {
        'fp': math.cos(theta),
        'fp es': 'atrasado' if Q > 0 else 'adelantado',
        '|S| [kVA]': S_mod / 1e3,
        'P [kW]': S_mod * math.cos(theta) / 1e3,
        'V pico [kV]': math.sqrt(2) * Vrms / 1e3,
        'S con la tensión [kVA]': S / 1e3,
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
