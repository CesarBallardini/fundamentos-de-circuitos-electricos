"""Ejemplo B.4 (Alexander y Sadiku, 3.ª ed., sección B.2, pp. A-13 y A-14): expresiones con formas mezcladas.

a) (2 + j5)(8e^{j10°}) / (2 + j4 + 2∠−40°): el libro la resuelve en polar; la suma del denominador pasa antes por
rectangular. b) j(3 − j4)* / ((−1 + j6)(2 + j)²): todos los datos están en rectangular. Aquí se calcula todo en
rectangular y se da a) en polar y b) en rectangular, como el libro.

El libro arrastra el denominador de a) redondeado (3.532 + j2.714 = 4.454∠37.54°) y por eso imprime 9.672; con
más cifras el módulo es 9.671.

Respuesta del libro: a) 9.672∠40.66°, b) 0.1622 − j0.027.
"""

import cmath
import math
import sys


def resolver():
    """Módulo y ángulo de a), parte real e imaginaria de b), con la unidad en la clave."""
    a = (2 + 5j) * 8 * cmath.exp(1j * math.radians(10)) / (2 + 4j + 2 * cmath.exp(1j * math.radians(-40)))
    b = 1j * (3 - 4j).conjugate() / ((-1 + 6j) * (2 + 1j) ** 2)
    return {
        'a) módulo': abs(a),
        'a) ángulo [°]': math.degrees(cmath.phase(a)),
        'b) parte real': b.real,
        'b) parte imaginaria': b.imag,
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
