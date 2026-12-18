"""Ejemplo 6.3 (Alexander y Sadiku, 3.ª ed., sección 6.2, pp. 220–221): la tensión a partir de la corriente.

Por un capacitor de 2 µF, descargado en t = 0, circula i = 6e^(−3000t) mA. Por (6.7),
v = (1/C)∫₀ᵗ i dτ = (6 mA/(3000 s⁻¹·2 µF))(1 − e^(−3000t)) = 1 − e^(−3000t) V. La tensión tiende a 1 V: la carga
total, 2 µC, dividida por C. Se calcula también v en t = 1 ms, integrando numéricamente la corriente.

Respuesta del libro: v = 1 − e^(−3000t) V.
"""

import math
import sys

from scipy import integrate


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 2e-6  # F

    def i(t):
        return 6e-3 * math.exp(-3000 * t)  # A

    v_final = 6e-3 / 3000 / C  # carga total / C
    v_1ms = integrate.quad(i, 0.0, 1e-3)[0] / C
    return {'v(t) [V]': '$1-e^{-3000t}$', 'v final [V]': v_final, 'v(1 ms) [V]': v_1ms}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
