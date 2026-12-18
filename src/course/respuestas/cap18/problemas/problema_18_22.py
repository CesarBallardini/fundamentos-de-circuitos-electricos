"""Problema 18.22 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedad de modulación con seno.

Propiedad de modulación con seno.

Planteo: sen ω0t = (e^(jω0t) − e^(−jω0t))/2j y corrimiento en frecuencia: (1/2j)[F(ω − ω0) − F(ω + ω0)], y 1/2j =
−j/2.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'resultado': (
            r'$\mathcal{F}[f(t)\operatorname{sen}\omega_0t] = \dfrac{j}{2}\left[F(\omega + '
            r'\omega_0) - F(\omega - \omega_0)\right]$'
        ),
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
