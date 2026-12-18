"""Ejemplo 2.4 (Alexander y Sadiku, 3.ª ed., sección 2.3, pp. 36–37): ramas, nodos y lazos de un circuito.

Figuras 2.12 y 2.13: una fuente de 10 V en serie con un resistor de 5 Ω alimenta un resistor de 6 Ω y una fuente
de corriente de 2 A en paralelo. Cada elemento es una rama, descrita por los dos nodos que une: 1 entre la fuente y
el resistor de 5 Ω, 2 arriba del paralelo y 3 toda la línea inferior. Los lazos independientes resultan de la
ecuación (2.12), b = l + n − 1.

Respuesta del libro: 4 ramas, 3 nodos y 2 lazos independientes.
"""

import sys

RAMAS = [
    ('1', '3'),  # fuente de 10 V
    ('1', '2'),  # resistor de 5 Ω
    ('2', '3'),  # resistor de 6 Ω
    ('2', '3'),  # fuente de corriente de 2 A
]


def resolver():
    """Las magnitudes pedidas (sin unidad: son cantidades)."""
    b = len(RAMAS)
    n = len({nodo for rama in RAMAS for nodo in rama})
    return {'ramas': b, 'nodos': n, 'lazos independientes': b - n + 1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
