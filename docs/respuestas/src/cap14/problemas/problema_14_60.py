"""Problema 14.60 (Alexander y Sadiku, 3.ª ed., sección 14.8): pasaaltas de primer orden con ganancia 10.

Un pasaaltas de primer orden es H = K·s/(s + ωc): H(∞) = K, la ganancia en la banda de paso, y |H| = K/√2 en
ωc. Con K = 10 y ωc = 50 rad/s queda H = 10s/(s + 50) (un pasaaltas inversor da −10s/(s + 50), con el mismo
módulo). La respuesta se escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    K, wc = 10, 50
    return {'H(s)': rf'$\frac{{{K}s}}{{s + {wc}}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
