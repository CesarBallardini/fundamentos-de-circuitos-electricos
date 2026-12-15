"""Problema 2.49 (Alexander y Sadiku, 3.ª ed., sección 2.7): de delta a estrella.

Dos deltas: a) tres lados de 12 Ω; b) 60 Ω entre a y b, 10 Ω entre b y c, 30 Ω entre c y a. Con la notación
del libro (Ra entre b y c, Rb entre c y a, Rc entre a y b), cada brazo de la estrella es el producto de los dos lados
que llegan a su terminal sobre la suma de los tres: R1 = RbRc/(Ra + Rb + Rc), y lo mismo con R2 y R3.
"""

import sys


def delta_a_estrella(ra, rb, rc):
    """Estrella (R1, R2, R3) equivalente a la delta: R1 = RbRc/(Ra + Rb + Rc), etc. (Ra es el lado opuesto a 1)."""
    suma = ra + rb + rc
    return rb * rc / suma, rc * ra / suma, ra * rb / suma


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    resultado = {}
    for inciso, delta in (('a', (12.0, 12.0, 12.0)), ('b', (10.0, 30.0, 60.0))):  # (Ra, Rb, Rc)
        R1, R2, R3 = delta_a_estrella(*delta)
        resultado[f'{inciso}) R1 (a) [Ω]'] = R1
        resultado[f'{inciso}) R2 (b) [Ω]'] = R2
        resultado[f'{inciso}) R3 (c) [Ω]'] = R3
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
