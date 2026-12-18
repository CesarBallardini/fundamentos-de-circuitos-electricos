"""Problema 6.80 (Alexander y Sadiku, 3.ª ed., sección 6.6): la ecuación que resuelve una computadora analógica.

Figura 6.93: dos integradores en cascada (1 MΩ, 1 µF), un inversor (100 kΩ) y un sumador (Rf = 1 MΩ) cuya salida
vuelve a la entrada del primer integrador. La salida del primero es −vo' y la del inversor vo'; el sumador recibe
vo por 500 kΩ, vo' por 200 kΩ y −f(t) (peso 1), y su salida es vo''. Los pesos son Rf/R: vo'' = −2vo − 5vo' + f.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rf = 1e6  # Ω
    b, c = Rf / 200e3, Rf / 500e3  # pesos de vo' y de vo
    return {'ecuación': f'$\\dfrac{{d^2v_o}}{{dt^2}}+{b:g}\\dfrac{{dv_o}}{{dt}}+{c:g}v_o=f(t)$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
