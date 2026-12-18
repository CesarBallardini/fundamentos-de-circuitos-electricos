"""Ejemplo 7.22 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 299): bobina de encendido de un automóvil.

Figura 7.78: una bobina de 4 Ω y 6 mH se alimenta con 12 V. Con el interruptor cerrado la corriente llega a
I = 12/4 A y la bobina guarda LI²/2; si el interruptor la corta en 1 µs, la tensión es del orden de L·ΔI/Δt.

Respuesta del libro: I = 3 A, W = 27 mJ y V = 18 kV.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, Vs, dt = 4.0, 6e-3, 12.0, 1e-6  # Ω, H, V, s
    I_final = Vs / R
    return {'I [A]': I_final, 'w [mJ]': 0.5 * L * I_final**2 * 1e3, 'v [kV]': L * I_final / dt / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
