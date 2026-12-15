"""Problema 18.8 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): escalón con rampa y pulso escalonado par.

a) 2 entre 0 y 1 y rampa de 2 a 0 entre 1 y 2; b) 2 para 1 < |t| < 2 y 1 para |t| < 1.

Planteo: a) escalón más rampa, por partes; b) señal par: 2 ∫ g cos ωt dt entre 0 y 2.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': r'$\dfrac{2(e^{-j\omega} - e^{-j2\omega} - j\omega)}{\omega^{2}}$',
        'b) G(ω)': r'$\dfrac{2(2\operatorname{sen} 2\omega - \operatorname{sen}\omega)}{\omega}$',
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
