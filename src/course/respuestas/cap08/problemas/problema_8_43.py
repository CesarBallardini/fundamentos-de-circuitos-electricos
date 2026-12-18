"""Problema 8.43 (Alexander y Sadiku, 3.ª ed., sección 8.5): R y C a partir de α y ωd.

Una rama R + C en paralelo con 0.5 H; 10 Ω y una llave que se abre la unen a 40 V. Después de abrir, R, C y L
forman un lazo serie cuya respuesta tiene α = 8 Np/s y ωd = 30 rad/s: α = R/2L da R, y
ω0² = ωd² + α² = 1/(LC) da C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    alfa, omega_d, L = 8.0, 30.0, 0.5  # Np/s, rad/s, H
    R = 2 * L * alfa  # Ω
    C = 1 / (L * (omega_d**2 + alfa**2))  # F
    return {'R [Ω]': R, 'C [mF]': C * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
