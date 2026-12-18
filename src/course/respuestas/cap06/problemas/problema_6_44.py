"""Problema 6.44 (Alexander y Sadiku, 3.ª ed., sección 6.4): un inductor en paralelo con un resistor.

Inductor de 100 mH en paralelo con 2 kΩ; la corriente del inductor es 50e^(−400t) mA. vL = L di/dt =
0.1·50 mA·(−400)e^(−400t); el resistor está entre los mismos nodos, así que vR = vL con la misma referencia, y la
suma vale el doble. w(0) = Li(0)²/2.
"""

import sys


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 100e-3  # H
    a = L * 50e-3 * -400  # V, coeficiente de e^(−400t) en vL
    return {
        'a) vL(t) [V]': f'${a:g}e^{{-400t}}$',
        'b) vR(t) [V]': f'${a:g}e^{{-400t}}$',
        'c) ¿vR + vL = 0?': f'no: vale {numero(2 * a)}e^(−400t) V; lo que se anula es vL − vR (LTK en el lazo)',
        'd) w(0) [µJ]': 0.5 * L * 0.050**2 * 1e6,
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
