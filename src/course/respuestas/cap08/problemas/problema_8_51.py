"""Problema 8.51 (Alexander y Sadiku, 3.ª ed., sección 8.6): lazo LC con una corriente inicial, en forma simbólica.

Una fuente io y R en el nodo p; una llave que se abre en t = 0 une p con q; de q a la referencia, L y C (tensión v)
en paralelo. La respuesta es simbólica.

Antes, en cd, el inductor lleva io y v = 0. Después, L y C forman un lazo sin pérdidas con ω0 = 1/√(LC) y
C·dv/dt(0+) = −io: v = −io·√(L/C)·sen(t/√(LC)).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Respuesta simbólica, válida para cualquier io, L y C.
    return {'ω0 [rad/s]': '$1/\\sqrt{LC}$', 'v(t) [V]': '$-i_o\\sqrt{L/C}\\,\\sin(t/\\sqrt{LC})$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
