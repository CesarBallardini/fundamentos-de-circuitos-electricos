"""Problema 14.65 (Alexander y Sadiku, 3.ª ed., sección 14.8): pasaaltas RC con un amplificador no inversor.

C en serie y R a tierra en la entrada no inversora; amplificador no inversor con Rf y Ri. El divisor da
V(+) = Vi·jωRC/(1 + jωRC) y la ganancia del no inversor, Vo = (1 + Rf/Ri)·V(+). La respuesta se escribe como
texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'H(ω)': r'$\left(1 + \frac{R_f}{R_i}\right)\frac{j\omega RC}{1 + j\omega RC}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
