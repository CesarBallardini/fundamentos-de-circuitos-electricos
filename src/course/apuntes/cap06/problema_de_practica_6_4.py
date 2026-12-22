"""Problema de práctica 6.4 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 221): tensión con una corriente en rampa.

Por un capacitor de 1 mF, descargado, circula la corriente de la figura 6.11: sube en línea recta de 0 a 100 mA
entre 0 y 2 ms y después queda constante. La tensión es la carga (el área bajo la corriente) dividida por C.

Respuesta del libro: 100 mV en 2 ms y 400 mV en 5 ms.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 1e-3  # F
    Imax, t1 = 0.1, 2e-3  # A y s: la rampa llega a 100 mA en 2 ms
    q2 = 0.5 * Imax * t1  # C, área del triángulo
    q5 = q2 + Imax * (5e-3 - t1)  # C, más el rectángulo de 2 a 5 ms
    return {'v(2 ms) [mV]': q2 / C * 1e3, 'v(5 ms) [mV]': q5 / C * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
