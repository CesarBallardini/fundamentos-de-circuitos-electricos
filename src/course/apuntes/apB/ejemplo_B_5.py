"""Ejemplo B.5 (Alexander y Sadiku, 3.ª ed., sección B.3, p. A-15): raíz cuadrada y cuarta potencia de A = 6 + j8.

En polar, A = 10∠53.13°. Con las identidades útiles del libro, la raíz cuadrada toma la raíz de la magnitud y
la mitad del ángulo; la potencia, la magnitud a la cuarta y cuatro veces el ángulo. El ángulo de A⁴ se da entre
0° y 360°, como el libro: 212.52° es el mismo que −147.48°. La otra raíz cuadrada es la opuesta, 3.162∠206.57°.

El libro imprime 26.56° para la raíz; el ángulo exacto, 26.5651°, redondea a 26.57°.

Respuesta del libro: a) √A = 3.162∠26.56°, b) A⁴ = 10 000∠212.52°.
"""

import cmath
import math
import sys


def resolver():
    """Módulo y ángulo de cada resultado, con la unidad en la clave."""
    A = 6 + 8j
    raiz = cmath.sqrt(A)  # la raíz principal: mitad del ángulo
    potencia = A**4
    return {
        'a) módulo de la raíz': abs(raiz),
        'a) ángulo de la raíz [°]': math.degrees(cmath.phase(raiz)),
        'b) módulo de A^4': abs(potencia),
        'b) ángulo de A^4 [°]': math.degrees(cmath.phase(potencia)) % 360,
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
