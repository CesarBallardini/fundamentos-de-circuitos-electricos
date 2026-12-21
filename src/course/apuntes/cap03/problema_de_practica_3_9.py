"""Problema de práctica 3.9 (Alexander y Sadiku, 3.ª ed., sección 3.6, p. 104): la matriz de lazo por inspección.

Circuito de la figura 3.30: lazo 1 exterior con la fuente de 24 V (terminal + arriba), 50 Ω arriba, 40 Ω y 80 Ω;
dentro, un rombo cuyo vértice superior se une con el inferior por 30 Ω y la fuente de 10 V (terminal − arriba) y
cuyo vértice izquierdo se une con el derecho por 10 Ω y 20 Ω; en los lados derechos, la fuente de 12 V (terminal +
arriba) y 60 Ω. Lazos 2 a 5 en los cuatro triángulos del rombo, en el orden arriba a la izquierda, arriba a la
derecha, abajo a la izquierda y abajo a la derecha; corrientes horarias.

Planteo por inspección, R·i = v (ohms y volts): en la diagonal, la suma de las resistencias de cada lazo; fuera, menos
la resistencia común; a la derecha, la suma de las subidas de tensión de las fuentes en el sentido del lazo. El libro
pide sólo el sistema; aquí además se resuelve.

Respuesta del libro: sólo el sistema, R = [170 −40 0 −80 0; −40 80 −30 −10 0; 0 −30 50 0 −20; −80 −10 0 90 0;
0 0 −20 0 80] y v = [24; 0; −12; 10; −10]; resolviéndolo, i1 = 0.4423 A, i2 = 0.2219 A, i3 = −0.1743 A,
i4 = 0.5289 A, i5 = −0.1686 A.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1                i2            i3            i4            i5
    A = np.array([[50 + 40 + 80,    -40,          0,            -80,          0],             # lazo 1
                  [-40,             40 + 30 + 10, -30,          -10,          0],             # lazo 2
                  [0,               -30,          30 + 20,      0,            -20],           # lazo 3
                  [-80,             -10,          0,            10 + 80,      0],             # lazo 4
                  [0,               0,            -20,          0,            20 + 60]])      # lazo 5
    # fmt: on
    b = np.array([24, 0, -12, 10, -10])
    i1, i2, i3, i4, i5 = np.linalg.solve(A, b)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'i4 [A]': i4,
        'i5 [A]': i5,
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
