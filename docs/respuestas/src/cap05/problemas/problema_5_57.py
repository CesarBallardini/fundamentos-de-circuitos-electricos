"""Problema 5.57 (Alexander y Sadiku, 3.ª ed., sección 5.8): inversor, sumador y no inversor.

Figura 5.84: un inversor de vs1 (25 kΩ, 50 kΩ) da vo1 = −2vs1; un sumador inversor con 100 kΩ de
realimentación recibe vo1 por 100 kΩ y vs2 por 50 kΩ: vo2 = −(vo1 + 2vs2); al final, un no inversor con 50 kΩ a
tierra y 100 kΩ de realimentación multiplica por 3. La respuesta es una expresión; el programa la escribe como
texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo': '$6v_{s1}-6v_{s2}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
