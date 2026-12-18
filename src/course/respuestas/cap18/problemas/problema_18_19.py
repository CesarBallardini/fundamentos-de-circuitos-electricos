"""Problema 18.19 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): un ciclo de coseno.

Un ciclo de cos 2πt, entre t = 0 y t = 1.

Planteo: cos 2πt = (e^(j2πt) + e^(−j2πt))/2; cada exponencial se integra entre 0 y 1.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'F(ω)': r'$\dfrac{j\omega(1 - e^{-j\omega})}{4\pi^{2} - \omega^{2}}$',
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
