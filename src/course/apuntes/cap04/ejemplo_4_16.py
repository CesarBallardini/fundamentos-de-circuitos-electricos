"""Ejemplo 4.16 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 157): modelo de Thevenin de una fuente medida.

Una fuente da 12.4 V en vacío y 12 V cuando alimenta una carga que consume 2 W (figura 4.62a). La tensión en
vacío es vs; la carga vale RL = vL²/pL, su corriente iL = vL/RL, y la caída interna vs − vL = Rs·iL da Rs. Con el
modelo (figura 4.62b), una carga de 8 Ω queda en un divisor de tensión.

Respuesta del libro: vs = 12.4 V, RL = 72 Ω, iL = 1/6 A, Rs = 2.4 Ω; con 8 Ω, v = 9.538 V.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    vs = 12.4  # tensión en vacío, V
    vl, pl = 12.0, 2.0  # con la carga conectada
    rl = vl**2 / pl
    il = vl / rl
    rs = (vs - vl) / il
    return {'vs [V]': vs, 'RL [Ω]': rl, 'iL [A]': il, 'Rs [Ω]': rs, 'v con 8 Ω [V]': vs * 8.0 / (8.0 + rs)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
