"""Problema de práctica 13.11 (Alexander y Sadiku, 3.ª ed., sección 13.6, p. 584): un autotransformador reductor.

Figura 13.45: V1 = 1 250 V sobre el devanado completo, V2 = 800 V en la toma, carga de 16 kVA. Sin pérdidas,
S = V1 I1 = V2 I2, y la parte común lleva la diferencia, Io = I2 − I1 (LCK en la toma). Comprobación: los
amperes-vuelta de la parte serie (450 V) y de la común (800 V) se compensan, 450 I1 = 800 Io.

Respuesta del libro: I1 = 12.8 A, I2 = 20 A, Io = 7.2 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2, S = 1250.0, 800.0, 16e3  # V, V, VA
    I1, I2 = S / V1, S / V2
    Io = I2 - I1
    return {
        'I1 [A]': I1,
        'I2 [A]': I2,
        'Io [A]': Io,
        'amperes-vuelta por volt, parte serie [A]': (V1 - V2) * I1 / 1000,
        'amperes-vuelta por volt, parte común [A]': V2 * Io / 1000,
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
