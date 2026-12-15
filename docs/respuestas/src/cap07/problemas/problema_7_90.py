"""Problema 7.90 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): punta atenuadora de un osciloscopio.

La punta tiene Rp = 6 MΩ en serie y el osciloscopio, Rs ∥ Cs; la atenuación es 10 y la constante de tiempo,
15 µs. El divisor Rs/(Rp + Rs) = 1/10 da Rs; el capacitor ve Rp ∥ Rs, así que τ = (Rp ∥ Rs)·Cs. Es un problema de
diseño: no lleva netlist.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rp = 6e6
    Rs = Rp / 9.0  # Rs/(Rp + Rs) = 1/10
    return {'Rs [kΩ]': Rs / 1e3, 'Cs [pF]': 15e-6 / par(Rp, Rs) * 1e12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
