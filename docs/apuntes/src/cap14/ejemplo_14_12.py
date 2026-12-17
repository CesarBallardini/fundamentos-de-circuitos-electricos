"""Ejemplo 14.12 (Alexander y Sadiku, 3.ª ed., sección 14.8, pp. 646–647): diseño de un pasabajas activo.

Pasabajas inversor de la figura 14.42: Ri a la entrada y Rf ∥ Cf en la realimentación, con H(s) =
−(Rf/Ri)/(1 + sRfCf). Una ganancia de cd de 4 y un corte de 500 Hz requieren 1/(RfCf) = 2π·500 y Rf/Ri = 4; con
Cf = 0.2 µF elegido, Rf = 1/(2π·500·Cf) y Ri = Rf/4. El libro forma el circuito con 1.6 kΩ y 400 Ω, que dan
H(0) = −Rf/Ri = −4.

Respuesta del libro: Rf = 1.59 kΩ y Ri = 397.5 Ω (el libro divide el valor redondeado 1.59 kΩ; Rf/4 = 397.9 Ω);
H(0) = −4.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Cf = 0.2e-6
    Rf = 1 / (2 * math.pi * 500 * Cf)
    Rf_normal, Ri_normal = 1.6e3, 400.0  # los valores con que el libro forma el circuito
    return {
        'Rf [kΩ]': Rf / 1e3,
        'Ri [Ω]': Rf / 4,
        'H(0)': -Rf_normal / Ri_normal,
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
