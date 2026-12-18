"""Problema 19.42 (Alexander y Sadiku, 3.ª ed., sección 19.4): el modelo híbrido de una red.

h11 = 600 Ω, h12 = 10⁻³, h21 = 120, h22 = 2 µS. El modelo de la figura 19.20 tiene, en la entrada, h11 en serie con una
fuente de tensión controlada h12·V2, y en la salida, una fuente de corriente controlada h21·I1 en paralelo con 1/h22 =
500 kΩ. Las respuestas son las dos mitades del circuito, en palabras.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'entrada': ('600 Ω en serie con una fuente de tensión controlada 10⁻³·V2 (+ hacia el borne +)'),
        'salida': (
            'fuente de corriente controlada 120·I1 con la flecha del borne + al borne − (así I2 = h21·I1 '
            'con la salida en corto), en paralelo con 1/h22 = 500 kΩ'
        ),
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
