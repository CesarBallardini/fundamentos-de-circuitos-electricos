"""Problema 11.68 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja de un RLC serie.

Una fuente de corriente Io cos ωt (Io de pico) alimenta R, L y C en serie. La impedancia es
Z = R + jωL + 1/(jωC) = R + j(ωL − 1/ωC), y S = ½Io²Z. La respuesta es una expresión, que se imprime como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'S [VA]': r'$\tfrac{1}{2}I_o^2\,[R + j(\omega L - 1/\omega C)]$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
