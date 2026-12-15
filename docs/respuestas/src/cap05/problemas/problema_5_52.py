"""Problema 5.52 (Alexander y Sadiku, 3.ª ed., sección 5.7): diseño de vo = 2v1 + 4v2 − 5v3 − v4.

Con resistores de 5 Ω a 100 Ω. Etapa 1: un sumador inversor con Rf = 40 Ω recibe v1 por 20 Ω y v2 por 10 Ω:
va = −(2v1 + 4v2). Etapa 2: un sumador inversor con Rf = 50 Ω recibe va por 50 Ω, v3 por 10 Ω y v4 por 50 Ω:
vo = −(va + 5v3 + v4). Es un diseño posible; hay otros. La respuesta es una descripción; el programa la escribe
como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'etapa 1': 'sumador inversor con Rf = 40 Ω; v1 por 20 Ω y v2 por 10 Ω: va = −(2v1 + 4v2)',
        'etapa 2': 'sumador inversor con Rf = 50 Ω; va por 50 Ω, v3 por 10 Ω y v4 por 50 Ω',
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
