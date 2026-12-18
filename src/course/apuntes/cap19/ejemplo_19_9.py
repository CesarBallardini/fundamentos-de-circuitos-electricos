"""Ejemplo 19.9 (Alexander y Sadiku, 3.ª ed., sección 19.5, p. 866): potencia máxima con los parámetros de transmisión.

Figura 19.34: [T] = [4, 20 Ω; 0.1 S, 2], con una fuente de 50 V y 10 Ω. Visto desde la carga, ZTh = (D·Zs + B)/(C·Zs +
A) y VTh = Vs/(A + C·Zs); la carga RL = ZTh recibe VTh²/(4·ZTh).

 Respuesta del libro: RL = 8 Ω, Pmáx = 3.125 W (VTh = 10 V).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    A, B, C, D = 4.0, 20.0, 0.1, 2.0
    Vs, Zs = 50.0, 10.0
    ZTh = (D * Zs + B) / (C * Zs + A)
    VTh = Vs / (A + C * Zs)
    return {
        'RL = ZTh [Ω]': ZTh,
        'VTh [V]': VTh,
        'Pmáx [W]': VTh**2 / (4 * ZTh),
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
