"""Problema 18.45 (Alexander y Sadiku, 3.ª ed., sección 18.4): RL con Thévenin y entrada exponencial.

Fuente vs = 10e^(−2t)u(t) V; 2 Ω en serie hacia 2 Ω en paralelo con 1 H; i es la corriente del inductor.

Planteo: Thévenin de la fuente con los dos resistores: Vth = Vs/2, Rth = 1 Ω; I = 5/((2 + jω)(1 + jω)).

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'i(t) [A]': '$5(e^{-t} - e^{-2t})u(t)$',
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
