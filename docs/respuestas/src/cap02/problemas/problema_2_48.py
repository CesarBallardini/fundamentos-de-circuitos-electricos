"""Problema 2.48 (Alexander y Sadiku, 3.ª ed., sección 2.7): de estrella a delta.

Dos estrellas: a) brazos de 10 Ω en a, b y c; b) brazos de 30 Ω en a, 20 Ω en b y 50 Ω en c. Con la notación
del libro, cada lado de la delta es la suma de los productos de los brazos dividida por el brazo opuesto:
Ra = (R1R2 + R2R3 + R3R1)/R1, y lo mismo con Rb y Rc. Ra va entre b y c, Rb entre c y a, Rc entre a y b.
"""

import sys


def estrella_a_delta(r1, r2, r3):
    """Delta (Ra, Rb, Rc) equivalente a la estrella (R1, R2, R3)."""
    suma = r1 * r2 + r2 * r3 + r3 * r1
    return suma / r1, suma / r2, suma / r3


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    resultado = {}
    for inciso, estrella in (('a', (10.0, 10.0, 10.0)), ('b', (30.0, 20.0, 50.0))):
        Ra, Rb, Rc = estrella_a_delta(*estrella)
        resultado[f'{inciso}) Ra (b–c) [Ω]'] = Ra
        resultado[f'{inciso}) Rb (c–a) [Ω]'] = Rb
        resultado[f'{inciso}) Rc (a–b) [Ω]'] = Rc
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
