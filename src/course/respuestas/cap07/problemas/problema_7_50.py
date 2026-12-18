"""Problema 7.50 (Alexander y Sadiku, 3.ª ed., sección 7.5): corriente de un resistor al conectar una fuente.

Una fuente de 30 mA y una llave que se cierra en t = 0 alimentan el nodo a: R1 = 1 kΩ de a a tierra (ix), R2 = 1 kΩ
de a a b, y en b el capacitor de 0.25 mF y R3 = 2 kΩ a tierra; el capacitor parte descargado. En 0+ es un
cortocircuito: ix es el divisor de corriente R2/(R1 + R2); en régimen está abierto: ix = 30 mA·(R2 + R3)/(R1 + R2 +
R3). τ = C·[R3 ∥ (R1 + R2)].
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, R3, C, Is = 1e3, 1e3, 2e3, 0.25e-3, 30e-3  # Ω, Ω, Ω, F, A
    ix0 = Is * R2 / (R1 + R2)
    ix_inf = Is * (R2 + R3) / (R1 + R2 + R3)
    tau = C * par(R3, R1 + R2)
    return {
        'τ [s]': tau,
        'ix(0+) [mA]': ix0 * 1e3,
        'ix(∞) [mA]': ix_inf * 1e3,
        'ix(t) [mA]': f'${ix_inf * 1e3:.4g} - {(ix_inf - ix0) * 1e3:.4g}e^{{-{1 / tau:.4g}t}}$',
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
