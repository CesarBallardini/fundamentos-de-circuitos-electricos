"""Problema 13.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): conexiones de cuatro devanados.

Cuatro devanados: a-b y c-d de 110 V (puntos en a y en d), e-f de 32 V (punto en e) y g-h de 18 V (punto en
g). En paralelo se unen los bornes con punto entre sí; en serie aditiva, el borne sin punto de un devanado se une
al borne con punto del otro, y en serie opuesta, los dos bornes sin punto. a) 32 − 18 = 14 V con 110 V; b) 32 + 18 =
50 V con 220 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    a = (
        f'{32 - 18} V con 110 V: primarios en paralelo (a con d, b con c); '
        'f unido con h y salida entre e y g (32 − 18)'
    )
    b = (
        f'{32 + 18} V con 220 V: primarios en serie (b unido con d, entrada entre a y c); '
        'f unido con g y salida entre e y h (32 + 18)'
    )
    return {'a)': a, 'b)': b}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
