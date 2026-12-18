"""Problema 9.81 (Alexander y Sadiku, 3.ª ed., sección 9.8): un puente de ca general.

Z1 = R1 = 400 Ω, Z2 = R2 + C2 en serie (600 Ω, 0.3 µF), Z3 = R3 = 1.2 kΩ y Zx desconocida. En equilibrio,
Zx = Z3·Z2/Z1 = 3(600 + 1/(jωC2)): una resistencia de 1.8 kΩ en serie con C2/3. El resultado no depende de la
frecuencia; se calcula a 1000 rad/s (cualquier otra da el mismo resultado).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, R3, C2 = 400.0, 600.0, 1.2e3, 0.3e-6
    omega = 1e3  # cualquier frecuencia da el mismo resultado
    Zx = R3 * (R2 + 1 / (1j * omega * C2)) / R1
    return {'Rx [kΩ]': Zx.real / 1e3, 'Cx [µF]': -1 / (omega * Zx.imag) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
