"""Problema 2.28 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): serie y paralelo.

Figura 2.92: una fuente de 40 V, un resistor de 14 Ω (v1) en serie con 15 Ω (v2) en paralelo con 10 Ω (v3).
Se reduce el paralelo, se halla la corriente y se aplica la ley de Ohm.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rp = 15.0 * 10.0 / (15.0 + 10.0)
    i = 40.0 / (14.0 + Rp)
    return {'v1 [V]': 14.0 * i, 'v2 [V]': Rp * i, 'v3 [V]': Rp * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
