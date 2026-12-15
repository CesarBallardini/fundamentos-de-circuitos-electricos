"""Problema 18.36 (Alexander y Sadiku, 3.ª ed., sección 18.4): salida de un circuito con H = 2/(jω + 2).

Circuito con H(ω) = 2/(jω + 2) y entrada e^(−4t)u(t) V, en reposo.

Planteo: Vo = H·Vs = 2/((jω + 2)(jω + 4)) = 1/(jω + 2) − 1/(jω + 4).

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'vo(t) [V]': '$(e^{-2t} - e^{-4t})u(t)$',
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
