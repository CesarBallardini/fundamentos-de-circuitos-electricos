"""Ejemplo 7.12 (Alexander y Sadiku, 3.ª ed., sección 7.6, p. 282): inductor cuando se abre el puente de un resistor.

Figura 7.51: 10 V, 2 Ω y 3 Ω en serie con el inductor de 1/3 H (i); el de 3 Ω está puenteado por un interruptor
que se abre en t = 0. Antes, el inductor es un cortocircuito e i(0) = 10/2 A; después, i(∞) = 10/(2 + 3) A y
τ = L/(2 + 3).

Respuesta del libro: i(t) = 2 + 3e^(−15t) A para t > 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 1.0 / 3.0  # H
    i0 = 10.0 / 2.0
    i_inf = 10.0 / (2.0 + 3.0)
    tau = L / (2.0 + 3.0)
    return {
        'i(0) [A]': i0,
        'i(∞) [A]': i_inf,
        'τ [s]': tau,
        'i(t) [A]': f'${i_inf:.4g} + {i0 - i_inf:.4g}e^{{-{1 / tau:.4g}t}}$',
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
