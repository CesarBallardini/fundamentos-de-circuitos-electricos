"""Ejemplo 11.5 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 466): la carga que extrae la máxima potencia.

Figura 11.8: la fuente de 10∠0° V (pico) alimenta, por un resistor de 4 Ω, un nodo del que baja una rama de
8 Ω en serie con −j6 Ω; de ese nodo sale un inductor de j5 Ω hacia la carga ZL. Con la fuente pasivada,
ZTh = j5 + 4 ∥ (8 − j6); sin carga no circula corriente por el inductor y VTh es la tensión de la rama 8 − j6 Ω,
por divisor. La carga óptima es ZL = ZTh* y recibe Pmáx = |VTh|²/(8RTh).

Respuesta del libro: ZL = 2.933 − j4.467 Ω, Pmáx = 2.368 W (ZTh = 2.933 + j4.467 Ω, VTh = 7.454∠−10.3° V).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = 10.0  # V, pico
    Zr = 8 - 6j  # Ω, la rama que baja
    ZTh = 5j + 4 * Zr / (4 + Zr)  # j5 en serie con 4 ∥ (8 − j6)
    VTh = Vs * Zr / (4 + Zr)  # divisor de tensión
    return {
        'ZTh [Ω]': ZTh,
        'VTh [V]': VTh,
        'ZL [Ω]': ZTh.conjugate(),
        'Pmáx [W]': abs(VTh) ** 2 / (8 * ZTh.real),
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
