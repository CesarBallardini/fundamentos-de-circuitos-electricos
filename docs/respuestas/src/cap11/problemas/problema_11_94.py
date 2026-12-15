"""Problema 11.94 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): capacitores o una subestación nueva.

Una subestación de 1 MVA trabaja a plena carga con fp 0.7, y se lleva a 0.95 con capacitores (30 USD/kVA)
en lugar de ampliar la subestación (120 USD/kVA). P = 700 kW queda fija; Qc = P(tan θ1 − tan θ2); la carga pasa a
P/0.95 kVA y libera el resto de la capacidad, que vale lo que costaría instalarla.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    P = 1e3 * 0.7  # kW
    Qc = P * (math.tan(math.acos(0.7)) - math.tan(math.acos(0.95)))  # kVAR
    liberada = 1e3 - P / 0.95  # kVA
    costo, ahorro = 30 * Qc, 120 * liberada
    return {
        'a) capacitores [kVAR]': Qc,
        'a) costo capacitores [USD]': costo,
        'b) capacidad liberada [kVA]': liberada,
        'b) ahorro [USD]': ahorro,
        'c) conviene': 'sí: el ahorro supera al costo' if ahorro > costo else 'no: el costo supera al ahorro',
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
