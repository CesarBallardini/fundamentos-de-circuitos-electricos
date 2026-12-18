"""Ejemplo 2.14 (Alexander y Sadiku, 3.ª ed., sección 2.7, p. 55): de delta a estrella.

Figura 2.50: una delta con Ra = 15 Ω (entre b y c), Rb = 10 Ω (entre c y a) y Rc = 25 Ω (entre a y b). Cada brazo de
la estrella es el producto de los dos lados de la delta que llegan a su terminal sobre la suma de los tres
(ecuaciones 2.49 a 2.51). Como control, la resistencia entre a y b (con c abierto) es la misma en las dos redes.

Respuesta del libro: R1 = 5 Ω, R2 = 7.5 Ω, R3 = 3 Ω.
"""

import sys


def resolver():
    """Los brazos de la estrella, con la unidad en la clave."""
    Ra, Rb, Rc = 15.0, 10.0, 25.0
    suma = Ra + Rb + Rc
    R1 = Rb * Rc / suma  # brazo en a
    R2 = Rc * Ra / suma  # brazo en b
    R3 = Ra * Rb / suma  # brazo en c
    # Control entre a y b: en la estrella R1 + R2; en la delta, Rc en paralelo con Ra + Rb. Las dos dan 12.5 Ω.
    return {'R1 [Ω]': R1, 'R2 [Ω]': R2, 'R3 [Ω]': R3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
