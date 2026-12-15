"""Problema 5.51 (Alexander y Sadiku, 3.ª ed., sección 5.7): diseño de un restador con dos amplificadores.

Etapa 1: un inversor de v1 con 10 kΩ y 10 kΩ da va = −v1. Etapa 2: un sumador inversor recibe va y v2 por
10 kΩ, con Rf = 10 kΩ: vo = −(va + v2) = v1 − v2. Es un diseño posible; hay otros. La respuesta es una
descripción; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'etapa 1': 'inversor de v1 con 10 kΩ y 10 kΩ: va = −v1',
        'etapa 2': 'sumador inversor con va y v2 por 10 kΩ y Rf = 10 kΩ',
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
