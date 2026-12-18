"""Problema 1.36 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): descarga de una batería.

Una batería de 160 Ah: a) la corriente que la descarga en 40 h, I = capacidad/t; b) cuánto dura a 1 mA,
t = capacidad/I, en días. Se supone que entrega toda su capacidad nominal a cualquier corriente.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    capacidad = 160.0  # Ah
    horas = capacidad / 1e-3  # h, a 1 mA
    return {'a) I [A]': capacidad / 40.0, 'b) t [días]': horas / 24.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
