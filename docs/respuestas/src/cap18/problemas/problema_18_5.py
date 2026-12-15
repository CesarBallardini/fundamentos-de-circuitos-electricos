"""Problema 18.5 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): diente de sierra impar.

Rampa de 0 a 1 entre −1 y 0, salto a −1 en el origen y rampa de −1 a 0 entre 0 y 1.

Planteo: Señal impar: H = −2j ∫ (t − 1) sen ωt dt entre 0 y 1.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(ω)': r'$\dfrac{2j(\omega - \operatorname{sen}\omega)}{\omega^{2}}$',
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
