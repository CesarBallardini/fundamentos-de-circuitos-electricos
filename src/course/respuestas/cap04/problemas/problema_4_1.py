"""Problema 4.1 (Alexander y Sadiku, 3.ª ed., sección 4.2): escalera alimentada con 1 V y con 10 V.

Figura 4.69: la fuente vs (+ arriba) alimenta 1 Ω en serie hasta el nodo b; de b bajan 8 Ω y la rama
5 Ω + 3 Ω, por cuyo 3 Ω baja io. Con 1 V: Req = 1 + 8 ∥ 8 = 5 Ω y el divisor de corriente entre las dos ramas de
8 Ω da io; por linealidad, con 10 V io es diez veces mayor.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    req = 1.0 + 8.0 * 8.0 / (8.0 + 8.0)  # 8 Ω en paralelo con 5 + 3 Ω
    i = 1.0 / req  # corriente de la fuente con vs = 1 V
    io = i * 8.0 / (8.0 + 8.0)  # divisor de corriente
    return {'io con 1 V [A]': io, 'io con 10 V [A]': 10.0 * io}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
