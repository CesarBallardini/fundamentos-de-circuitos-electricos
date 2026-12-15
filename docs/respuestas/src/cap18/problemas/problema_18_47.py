"""Problema 18.47 (Alexander y Sadiku, 3.ª ed., sección 18.4): RC paralelo alimentado por corriente.

Fuente is = 8e^(−t)u(t) A en serie con 2 Ω sobre 1 Ω en paralelo con ½ F; vo es la del paralelo.

Planteo: El resistor en serie con la fuente de corriente no cambia la corriente; Vo = Is/(1 + jω/2) = 16/((1 +
jω)(2 + jω)).

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'vo(t) [V]': '$16(e^{-t} - e^{-2t})u(t)$',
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
