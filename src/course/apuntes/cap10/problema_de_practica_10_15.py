"""Problema de práctica 10.15 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 439): multiplicador de capacitancia.

Figura 10.41 con R1 = 10 kΩ, R2 = 10 MΩ y C = 10 nF: seguidor A1 en la entrada, inversor A2 de ganancia −R2/R1, y el
capacitor C de la salida de A2 a la entrada.

Planteo: con (10.7), Ceq = (1 + R2/R1)C. Comprobación con una entrada de prueba de 1 V a 1 kHz (datos supuestos):
la corriente de entrada es jωC(Vi − Vo), con Vo = −(R2/R1)Vi, y Ceq = Im(Ii)/ω.

Respuesta del libro: 10 µF (redondeado; el valor es 10.01 µF).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, C = 10e3, 10e6, 10e-9
    ganancia = -R2 / R1
    Ceq = (1 + R2 / R1) * C
    w = 2 * math.pi * 1000  # entrada de prueba de 1 V a 1 kHz
    Ii = 1j * w * C * (1 - ganancia)
    return {
        'ganancia del inversor': ganancia,
        'Ceq [µF]': Ceq * 1e6,
        'Ii con 1 V a 1 kHz [mA]': Ii * 1e3,
        'Ceq desde Ii [µF]': Ii.imag / w * 1e6,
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
