"""Ejemplo 3.5 (Alexander y Sadiku, 3.ª ed., sección 3.4, pp. 95–96): análisis de lazo con dos lazos.

Circuito de la figura 3.18: fuente de 15 V (+ arriba) a la izquierda; 5 Ω arriba a la izquierda (I1); rama
central con 10 Ω y una fuente de 10 V (+ arriba), recorrida por I3 hacia abajo; 6 Ω arriba a la derecha (I2) y
4 Ω en la rama derecha. Corrientes de lazo i1 e i2 en sentido horario.

Planteo: LTK en cada lazo, −15 + 5i1 + 10(i1 − i2) + 10 = 0 y 6i2 + 4i2 + 10(i2 − i1) − 10 = 0; después
I1 = i1, I2 = i2 e I3 = i1 − i2 (redondeado a 12 decimales: es cero y no debe mostrar el residuo del cálculo).

Respuesta del libro: I1 = 1 A, I2 = 1 A, I3 = 0.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1      i2
    A = np.array([[5 + 10, -10],          # lazo 1: −15 + 5i1 + 10(i1 − i2) + 10 = 0
                  [-10,    6 + 4 + 10]])  # lazo 2: 6i2 + 4i2 + 10(i2 − i1) − 10 = 0
    # fmt: on
    b = np.array([15 - 10, 10])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'I3 [A]': round(i1 - i2, 12) + 0.0,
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
