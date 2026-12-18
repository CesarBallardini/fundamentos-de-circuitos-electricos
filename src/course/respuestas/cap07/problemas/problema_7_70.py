"""Problema 7.70 (Alexander y Sadiku, 3.ª ed., sección 7.7): integrador no inversor.

Una llave conecta vs = 20 mV, en t = 0, a la entrada no inversora; la inversora va a tierra por 20 kΩ y a la salida
por 5 µF, descargado. La entrada inversora sigue a vs, así que por 20 kΩ circula vs/20 kΩ, constante, que sale
del capacitor: vo = vs + vs·t/(RC), RC = 0.1 s. La respuesta es una expresión: el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vs, R, C = 0.02, 20e3, 5e-6
    pendiente = vs / (R * C)  # V/s
    return {'vo(t) [V]': f'${vs:.4g} + {pendiente:.4g}t$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
