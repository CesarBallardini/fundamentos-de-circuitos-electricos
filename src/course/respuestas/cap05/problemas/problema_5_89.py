"""Problema 5.89 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diseño de vo = 12vs − 10.

Con dos amplificadores, una batería de 6 V y resistores. Etapa 1: un inversor de vs con 10 kΩ y 120 kΩ da
va = −12vs. Etapa 2: un sumador inversor con Rf = 10 kΩ recibe va por 10 kΩ y la batería por 6 kΩ:
vo = −(va + (10/6)·6) = 12vs − 10. Es un diseño posible; hay otros. La respuesta es una descripción; el
programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'etapa 1': 'inversor de vs con 10 kΩ y 120 kΩ: va = −12vs',
        'etapa 2': 'sumador inversor con Rf = 10 kΩ; va por 10 kΩ y la batería de 6 V por 6 kΩ',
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
