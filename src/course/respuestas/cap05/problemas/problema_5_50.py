"""Problema 5.50 (Alexander y Sadiku, 3.ª ed., sección 5.7): diseño de un circuito que duplica la diferencia.

a) Un amplificador de diferencia con R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ da vo = (R2/R1)(v2 − v1) =
2(v2 − v1). b) Con dos amplificadores: un inversor de v2 (10 kΩ, 10 kΩ) y un sumador inversor que recibe v1 y
−v2 por 10 kΩ, con Rf = 20 kΩ: vo = −2(v1 − v2). Son diseños posibles; hay otros. La respuesta es una
descripción; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {
        'a)': 'amplificador de diferencia con R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ',
        'b)': ('inversor de v2 (10 kΩ, 10 kΩ) y sumador inversor con v1 y −v2 por 10 kΩ y Rf = 20 kΩ'),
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
