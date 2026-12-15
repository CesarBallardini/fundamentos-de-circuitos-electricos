"""Problema 18.30 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): respuesta al impulso desde entrada y salida.

Respuesta al impulso h(t) a partir de un par entrada-salida, H = Y/X.

Planteo: H = Y/X: a) Y = 2/jω (sgn) y X = 1/(a + jω), H = 2 + 2a/jω; b) H = (1 + jω)/(2 + jω) = 1 − 1/(2 + jω); c)
X = 1, h = y. Nota: a) y(t) = u(t) − u(−t) es sgn(t). h no es causal ni estable: el sistema existe sólo en el
sentido de límite.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) h(t)': r'$2\delta(t) + a\operatorname{sgn}(t)$',
        'b) h(t)': r'$\delta(t) - e^{-2t}u(t)$',
        'c) h(t)': r'$e^{-at}\operatorname{sen}(bt)\,u(t)$',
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
