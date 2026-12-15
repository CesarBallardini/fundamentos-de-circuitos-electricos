"""Ejemplo 18.8 (Alexander y Sadiku, 3.ª ed., sección 18.4, p. 831): una senoide, con la transformada.

Figura 18.20: una fuente is = 10 sen 2t A (flecha hacia arriba) alimenta un resistor de 2 Ω en paralelo con una
rama de 4 Ω y 0.5 F; io es la corriente de esa rama. El divisor de corriente da H(ω) = jω/(1 + j3ω), y la fuente
tiene Is(ω) = j10π[δ(ω + 2) − δ(ω − 2)]. La inversa (18.9) con la propiedad de selección deja dos términos
conjugados: io = (1/2π)[−j10π H(2)e^(j2t) + j10π H(−2)e^(−j2t)] = 2 Re{−j5 H(2) e^(j2t)}, una senoide de
amplitud 10|H(2)| y fase la de −jH(2).

Respuesta del libro: io(t) = 3.288 cos(2t − 80.54°) A.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    w = 2.0  # rad/s
    H = 1j * w / (1 + 3j * w)  # Io/Is
    c = -5j * H  # coeficiente de e^(j2t); el de e^(−j2t) es su conjugado
    amplitud = 2 * abs(c)
    fase = math.degrees(cmath.phase(c))
    return {
        'Io [A]': amplitud,
        'fase de io [°]': fase,
        'io(t) [A]': f'{amplitud:.4g} cos(2t − {-fase:.2f}°)',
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
