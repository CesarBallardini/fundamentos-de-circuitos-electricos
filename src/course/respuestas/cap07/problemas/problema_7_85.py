"""Problema 7.85 (Alexander y Sadiku, 3.ª ed., sección 7.9): oscilador de relajación con una lámpara de neón.

120 V y 4 MΩ cargan 6 µF; la lámpara de neón, en paralelo con el capacitor, enciende a 75 V (120 Ω) y se apaga a
30 V (resistencia infinita). Encendida, el capacitor se descarga de 75 V a 30 V hacia el Thevenin 120·120/(4 MΩ +
120) V con τ = (4 MΩ ∥ 120 Ω)·6 µF; apagada, se carga de 30 V a 75 V hacia 120 V con τ = 4 MΩ·6 µF. b) se toma
como el tiempo con la lámpara apagada; el período suma los dos.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_lampara = 120.0
    VTh = 120.0 * r_lampara / (4e6 + r_lampara)
    encendida = par(4e6, r_lampara) * 6e-6 * math.log((75.0 - VTh) / (30.0 - VTh))
    apagada = 4e6 * 6e-6 * math.log((120.0 - 30.0) / (120.0 - 75.0))
    return {
        'a) t encendida [ms]': encendida * 1e3,
        'b) t entre destellos [s]': apagada,
        'periodo [s]': apagada + encendida,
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
