"""Problema 11.11 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia en un RC paralelo recorrido por una corriente.

La corriente i = 2 sen(377t + 22°) mA (pico) recorre la red de puerto Zab = R ∥ C, con R = 10 kΩ y C = 200 nF.
P = ½Im²·Re(Zab), con Re(Zab) = R/(1 + ω²R²C²); la fase de la corriente no influye.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C, omega, Im = 1e4, 200e-9, 377.0, 2e-3  # Ω, F, rad/s, A (pico)
    Zab = 1 / (1 / R + 1j * omega * C)
    return {'P [W]': 0.5 * Im**2 * Zab.real}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
