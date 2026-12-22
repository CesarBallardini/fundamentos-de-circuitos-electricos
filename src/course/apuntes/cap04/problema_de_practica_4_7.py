"""Problema de práctica 4.7 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 138): transformación con fuente controlada.

Circuito de la figura 4.22: una fuente de 4 A inyecta en el nodo t; de t bajan 10 Ω (con ix hacia abajo) y la rama
de 5 Ω en serie con la fuente controlada 2ix, cuyo terminal − está arriba.

Planteo: la fuente controlada en serie con 5 Ω pasa a una fuente de corriente de 2ix/5 = 0.4ix que saca corriente
del nodo t, en paralelo con 5 Ω. Con v = 10·ix, la LCK en t es 4 = ix + 10·ix/5 + 0.4·ix.

Respuesta del libro: ix = 1.176 A.
"""

import sys


def resolver():
    """La LCK del nodo t después de la transformación; devuelve ix y la tensión del nodo, con la unidad en la clave."""
    i_x = 4 / (1 + 10 / 5 + 2 / 5)  # A
    return {
        'ix [A]': i_x,
        'v [V]': 10 * i_x,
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
