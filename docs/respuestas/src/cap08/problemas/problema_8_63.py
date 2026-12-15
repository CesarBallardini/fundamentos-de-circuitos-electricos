"""Problema 8.63 (Alexander y Sadiku, 3.ª ed., sección 8.8): integrador que alimenta un inductor.

Un integrador inversor (R desde vs hasta la entrada inversora, C de ahí a la salida) alimenta un inductor L
(corriente i) a la referencia.

La salida del integrador cumple dvo/dt = −vs/(RC), y en el inductor vo = L·di/dt; derivando una vez:
d²i/dt² = −vs/(RLC). La respuesta es simbólica.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Respuesta simbólica: dvo/dt = −vs/(RC) y vo = L·di/dt.
    return {'ecuación': '$\\frac{d^2i}{dt^2} = -\\frac{v_s}{RLC}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
