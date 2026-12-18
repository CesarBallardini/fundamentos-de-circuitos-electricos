"""Problema 18.4 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): onda en V.

Onda en V: g = 2|t| para |t| < 1 (vale 2 en los extremos y 0 en el origen), nula fuera.

Planteo: Señal par: G = 2 ∫ 2t cos ωt dt entre 0 y 1, por partes.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'G(ω)': r'$\dfrac{4(\cos\omega + \omega\operatorname{sen}\omega - 1)}{\omega^{2}}$',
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
