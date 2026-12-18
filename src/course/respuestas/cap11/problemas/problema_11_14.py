"""Problema 11.14 (Alexander y Sadiku, 3.ª ed., sección 11.3): carga para la máxima transferencia de potencia.

is = 5 cos 40t A (pico) entra al nodo a, del que bajan 7.5 mH y 12 Ω; de a, 40 mF y 8 Ω en serie llevan a la
carga, entre c y tierra. Sin carga no circula corriente por la rama serie: VTh = Is·(j0.3 ∥ 12);
ZTh = 8 + 1/(jωC) + (j0.3 ∥ 12). ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is, omega = 5.0, 40.0  # A (pico), rad/s
    ZL = 1j * omega * 7.5e-3  # Ω
    Zp = ZL * 12 / (ZL + 12)  # 7.5 mH ∥ 12 Ω
    VTh = Is * Zp
    ZTh = 8 + 1 / (1j * omega * 40e-3) + Zp
    return {'ZTh [Ω]': ZTh, 'ZL [Ω]': ZTh.conjugate(), 'Pmáx [W]': abs(VTh) ** 2 / (8 * ZTh.real)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
