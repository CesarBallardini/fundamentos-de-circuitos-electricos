"""Problema 4.23 (Alexander y Sadiku, 3.ª ed., sección 4.4): corriente y potencia del resistor de 8 Ω.

Figura 4.91: la fuente de 3 A entra al nodo l, del que bajan 10 Ω; 8 Ω de l a m; 6 Ω de m a tierra; 3 Ω de m a
la fuente de 15 V (+ arriba). 3 A ∥ 10 Ω pasa a 30 V con 10 Ω, que con el 8 Ω son 30 V con 18 Ω; 15 V con 3 Ω pasa a
5 A ∥ 3 Ω. La LCK en m da vm, y la corriente del 8 Ω es (30 − vm)/18; su potencia, 8i².
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vm = (30.0 / 18.0 + 5.0) / (1.0 / 18.0 + 1.0 / 6.0 + 1.0 / 3.0)  # LCK en m
    i8 = (30.0 - vm) / 18.0
    return {'i 8 Ω [A]': i8, 'p 8 Ω [W]': 8.0 * i8**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
