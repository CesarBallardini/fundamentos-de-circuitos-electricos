"""Problema 18.59 (Alexander y Sadiku, 3.ª ed., sección 18.7): salida desde la respuesta al impulso.

Sistema lineal cuya respuesta a 2δ(t) es 10e^(−2t) − 6e^(−4t); salida con entrada 4e^(−t)u(t).

Planteo: H = Vo/Vi = 5/(2 + jω) − 3/(4 + jω); con Vi = 4/(1 + jω), fracciones parciales de H·Vi. Nota: Se supone
que la respuesta dada es causal, es decir, multiplicada por u(t).

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'vo(t) [V]': '$(16e^{-t} - 20e^{-2t} + 4e^{-4t})u(t)$',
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
