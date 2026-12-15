"""Problema 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK con cuatro incógnitas.

Figura 2.77: nodos TL, n2, n3 y TR en la fila superior y 0 abajo. Corrientes, en A: I1 de 0 a TL, I2 de n2 a
TL, 2 de TL a TR, 7 de n2 a n3, I4 de TR a n3, 3 de n2 a 0, I3 de n3 a 0 y 4 de TR a 0. La LCK en TR, n3, n2 y TL,
en ese orden, da una incógnita por nodo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I4 = 2.0 - 4.0  # nodo TR: entra 2, salen I4 y 4
    I3 = 7.0 + I4  # nodo n3: entran 7 e I4, sale I3
    I2 = -7.0 - 3.0  # nodo n2: salen I2, 7 y 3; no entra nada
    I1 = 2.0 - I2  # nodo TL: entran I1 e I2, sale 2
    return {'I1 [A]': I1, 'I2 [A]': I2, 'I3 [A]': I3, 'I4 [A]': I4}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
