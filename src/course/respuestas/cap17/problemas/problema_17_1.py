"""Problema 17.1 (Alexander y Sadiku, 3.ª ed., sección 17.2): periodicidad de siete funciones.

Una suma de senoides es periódica si todas sus frecuencias son múltiplos enteros de una ω0, su máximo común
divisor, y entonces T = 2π/ω0. a) π, 3π y 5π: ω0 = π. b) 1 y 2π no tienen razón racional. c) sen 3t cos 4t =
(sen 7t − sen t)/2: ω0 = 1. d) cos² t = (1 + cos 2t)/2: ω0 = 2. e) 0.4π y 0.6π: ω0 = 0.2π. f) una constante
cumple f(t + T) = f(t) con cualquier T, pero no tiene un período mínimo. g) e^(−πt) decrece siempre.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w0_a = math.pi * math.gcd(1, 3, 5)  # cos πt, cos 3πt y cos 5πt
    w0_c = 1.0 * math.gcd(7, 1)  # sen 3t cos 4t = (sen 7t − sen t)/2
    w0_d = 2.0  # cos² t = (1 + cos 2t)/2
    w0_e = math.pi * math.gcd(4, 6) / 10  # 0.4π y 0.6π
    return {
        'a) T [s]': 2 * math.pi / w0_a,
        'b)': 'no es periódica',
        'c) T [s]': 2 * math.pi / w0_c,
        'd) T [s]': 2 * math.pi / w0_d,
        'e) T [s]': 2 * math.pi / w0_e,
        'f)': 'periódica con cualquier T: una constante no tiene período fundamental',
        'g)': 'no es periódica',
        'si se exige un período fundamental: f)': 'no es periódica',
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
