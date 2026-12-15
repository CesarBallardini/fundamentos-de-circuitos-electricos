"""Problema 5.46 (Alexander y Sadiku, 3.ª ed., sección 5.6): diseño de −vo = (v1 − v2)/3 + v3/2 con dos amplificadores.

Etapa 1: un inversor de ganancia −1 (10 kΩ y 10 kΩ) da va = −v2. Etapa 2: un sumador inversor con
Rf = 10 kΩ recibe v1 por 30 kΩ, va por 30 kΩ y v3 por 20 kΩ: vo = −(v1/3 + va/3 + v3/2) =
−[(v1 − v2)/3 + v3/2]. Es un diseño posible; hay otros. La respuesta es una descripción; el programa la escribe
como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'etapa 1': 'inversor de v2 con 10 kΩ y 10 kΩ: va = −v2',
        'etapa 2': 'sumador inversor con Rf = 10 kΩ; v1 por 30 kΩ, va por 30 kΩ y v3 por 20 kΩ',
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
