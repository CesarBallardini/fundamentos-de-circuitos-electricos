"""Problema 18.38 (Alexander y Sadiku, 3.ª ed., sección 18.4): RL serie con un escalón.

RL serie de 1 Ω y 1 H alimentado por un escalón unitario de tensión; i es la corriente de la malla.

Planteo: Vs = πδ(ω) + 1/jω; I = Vs/(1 + jω) = πδ(ω) + 1/jω − 1/(1 + jω). Nota: Se tomó vs = u(t), nula antes de t =
0, que es lo que dice el enunciado al darla para t > 0.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'i(t) [A]': '$(1 - e^{-t})u(t)$',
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
