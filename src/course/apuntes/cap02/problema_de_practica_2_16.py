"""Problema de práctica 2.16 (Alexander y Sadiku, 3.ª ed., sección 2.8, p. 60): diez lámparas en paralelo y en serie.

Diez lámparas de 40 W se conectan a una toma de 110 V, primero las diez en paralelo y después las diez en serie. Con
cada lámpara disipando sus 40 W en las dos conexiones (la lectura que da la respuesta del libro), las diez toman
400 W de la toma: la línea lleva 400/110 A. En paralelo esa corriente se reparte entre las diez; en serie, las
recorre a todas.

Respuesta del libro: 0.364 A (en paralelo), 3.64 A (en serie).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n, p, v = 10, 40.0, 110.0  # lámparas, W por lámpara, V de la toma
    i_linea = n * p / v
    r_paralelo = v**2 / p  # cada lámpara del paralelo tiene los 110 V
    r_serie = p / i_linea**2  # cada lámpara de la serie disipa 40 W con la corriente de línea
    return {
        'i paralelo [A]': i_linea / n,
        'i serie [A]': i_linea,
        'R paralelo [Ω]': r_paralelo,
        'R serie [Ω]': r_serie,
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
