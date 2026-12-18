"""Problema 6.82 (Alexander y Sadiku, 3.ª ed., sección 6.6): amplificador con un término integral.

Amplificador con vo = 10vs + 2∫vs dt, de un solo amplificador: no inversor con Ri de la entrada inversora a la
referencia y, de la salida a esa entrada, Rf en serie con C. La corriente vs/Ri recorre Rf y C:
vo = vs + (Rf/Ri)vs + (1/RiC)∫vs dt, así que 1 + Rf/Ri = 10 y 1/(RiC) = 2. Con Ri = 100 kΩ; es un diseño posible.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Ri = 100e3  # Ω
    return {'Ri [kΩ]': Ri / 1e3, 'Rf [kΩ]': (10 - 1) * Ri / 1e3, 'C [µF]': 1 / (2 * Ri) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
