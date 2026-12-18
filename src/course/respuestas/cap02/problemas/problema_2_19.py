"""Problema 2.19 (Alexander y Sadiku, 3.ª ed., sección 2.4): potencias de tres fuentes en una malla.

Figura 2.83: una malla con 12 V (+ arriba), 10 V (+ a la izquierda), un resistor de 3 Ω con I hacia abajo y una
fuente de −8 V (+ a la izquierda) abajo. LTK en sentido horario: 12 − 10 − 3I + (−8) = 0. La potencia que
suministra cada fuente es v·i con la corriente saliendo por su +; una potencia suministrada negativa indica que la
fuente absorbe.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_malla = (12.0 - 10.0 - 8.0) / 3.0  # A
    return {
        'I [A]': I_malla,
        'p 3 Ω [W]': 3.0 * I_malla**2,
        'p sum. 12 V [W]': 12.0 * I_malla,
        'p sum. 10 V [W]': -10.0 * I_malla,
        'p sum. −8 V [W]': -8.0 * I_malla,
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
