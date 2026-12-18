"""Problema 6.30 (Alexander y Sadiku, 3.ª ed., sección 6.3): tensión de un capacitor con corriente triangular.

Figura 6.62: una fuente de corriente triangular (sube a 60 mA en 1 s y vuelve a 0 en 2 s) carga 6 µF en serie con
3 µF, descargados. La serie lleva la corriente de la fuente: vo = (1/3 µF)∫₀ᵗ is dτ. En 0 < t < 1 s,
is = 60t mA y vo = (60 mA/3 µF)t²/2; en 1 < t < 2 s, is = 60(2 − t) mA, que integrada da 10(4t − t² − 2) kV;
después, el valor final 20 kV.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a = 60e-3 / 3e-6 / 2 / 1e3  # kV/s², coeficiente de t² en el primer tramo
    return {'vo(t) [kV]': f'${a:g}t^2$ en 0 < t < 1 s; ${a:g}(4t-t^2-2)$ en 1 < t < 2 s; {2 * a:g} en t > 2 s'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
