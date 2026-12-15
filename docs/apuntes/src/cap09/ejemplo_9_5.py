"""Ejemplo 9.5 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 383): senoides de dos fasores.

a) I = −3 + j4 A, en el segundo cuadrante: 5∠126.87° A, es decir i = 5 cos(ωt + 126.87°) A.
b) V = j8e^(−j20°) V = (1∠90°)(8∠−20°) = 8∠70° V, es decir v = 8 cos(ωt + 70°) V.

Respuesta del libro: a) i = 5 cos(ωt + 126.87°) A; b) v = 8 cos(ωt + 70°) V.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    I_fasor = -3 + 4j
    V = 8j * cmath.exp(-1j * math.radians(20))
    return {
        'a) Im [A]': abs(I_fasor),
        'a) φ [°]': math.degrees(cmath.phase(I_fasor)),
        'b) Vm [V]': abs(V),
        'b) φ [°]': math.degrees(cmath.phase(V)),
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
