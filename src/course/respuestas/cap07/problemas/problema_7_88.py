"""Problema 7.88 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): diferenciador o integrador.

RC serie de 300 kΩ y 200 pF excitado por un pulso de duración T. Es un diferenciador (salida en el resistor) si
τ < 0.1T, es decir T > 10τ, y un integrador (salida en el capacitor) si τ > 10T, es decir T < τ/10. En a) se
toma la duración mínima con que el circuito actúa como diferenciador.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = 300e3 * 200e-12
    return {'τ [µs]': tau * 1e6, 'a) T mínimo [µs]': tau / 0.1 * 1e6, 'b) T máximo [µs]': tau / 10.0 * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
