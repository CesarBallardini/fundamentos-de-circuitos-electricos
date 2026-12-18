"""Ejemplo 6.6 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 224): capacitancia equivalente de una red serie-paralelo.

Figura 6.16: entre a y b, un capacitor de 60 µF en serie lleva a un nodo del que bajan 20 µF, 6 µF y la rama de
5 µF en serie con 20 µF. Se reduce: 20 µF serie 5 µF da 4 µF; con 6 µF y 20 µF en paralelo, 30 µF; en serie con
60 µF, Ceq.

Respuesta del libro: Ceq = 20 µF.
"""

import sys


def serie(*capacitancias):
    """Capacitancia equivalente de capacitores en serie."""
    return 1.0 / sum(1.0 / c for c in capacitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    abajo = 20.0 + 6.0 + serie(5.0, 20.0)  # µF, las tres ramas en paralelo
    return {'Ceq [µF]': serie(60.0, abajo)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
