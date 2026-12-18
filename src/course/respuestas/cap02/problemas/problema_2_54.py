"""Problema 2.54 (Alexander y Sadiku, 3.ª ed., sección 2.7): resistencias de entrada de dos pares de terminales.

Figura 2.118: dos secciones en T entre los pares a-b y c-d: 50 Ω de a a N1, 100 Ω de N1 a b, 150 Ω de N1 a N2,
60 Ω de N2 a c, 100 Ω de N2 a d y 150 Ω de b a d. Cada resistencia se calcula con el otro par abierto: el resistor
de 60 Ω (o el de 50 Ω) no conduce.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Rab [Ω]': 50.0 + par(100.0, 150.0 + 100.0 + 150.0),
        'b) Rcd [Ω]': 60.0 + par(100.0, 150.0 + 100.0 + 150.0),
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
