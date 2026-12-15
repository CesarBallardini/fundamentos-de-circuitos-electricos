"""Problema 11.90 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): capacitores para un generador.

Un turbogenerador de 2000 kW con fp 0.85 a plena carga (capacidad 2000/0.85 kVA) recibe 300 kW más con fp 0.8,
ambos atrasados. Con P = 2300 kW, la potencia reactiva que admite sin pasar de su capacidad es √(S² − P²); los
capacitores compensan el resto.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    nominal = 2000e3 / 0.85  # VA
    S = complex(2000e3, 2000e3 * math.tan(math.acos(0.85))) + complex(300e3, 300e3 * math.tan(math.acos(0.8)))
    Q_admisible = math.sqrt(nominal**2 - S.real**2)
    return {'S nominal [VA]': nominal, 'Q sin capacitores [VAR]': S.imag, 'Qc [VAR]': S.imag - Q_admisible}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
