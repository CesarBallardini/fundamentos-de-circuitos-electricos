"""Ejemplo 4.7 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 138): transformación de fuentes con una dependiente.

Figura 4.20: una fuente de 6 V (+ arriba) en serie con 2 Ω llega al nodo x, del que baja otro resistor de 2 Ω
(vx, + arriba); entre x y el + de la fuente de 18 V hay un resistor de 4 Ω en paralelo con la fuente controlada
0.25vx, que inyecta en x. Transformaciones: 6 V con 2 Ω pasa a 3 A ∥ 2 Ω y, con el otro 2 Ω, a 3 V en serie con
1 Ω; 0.25vx ∥ 4 Ω pasa a una fuente vx en serie con 4 Ω. La LTK de la malla da −3 + 5i + vx + 18 = 0, y la del lazo
de 3 V, 1 Ω y vx, vx = 3 − i.

Respuesta del libro: i = −4.5 A, vx = 7.5 V.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    # −3 + 5i + vx + 18 = 0 con vx = 3 − i: 4i = 3 − 18 − 3
    i = (3.0 - 18.0 - 3.0) / (5.0 - 1.0)
    return {'i [A]': i, 'vx [V]': 3.0 - i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
