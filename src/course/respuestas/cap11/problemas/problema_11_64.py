"""Problema 11.64 (Alexander y Sadiku, 3.ª ed., sección 11.7): corriente de una fuente en paralelo con otra.

Una fuente de corriente Is, una carga de 8 + j12 Ω y una fuente de 120∠0° V, los tres en paralelo; la fuente de
tensión entrega 2.5 kW y 0.4 kVAR adelantados (Q entregada negativa: 2500 − j400 VA). Conservación: lo que
entregan las dos fuentes es lo que absorbe la carga, Vrms²/Z*; Is = [(Scarga − SVs)/V]*. Fasores eficaces.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V = 120.0  # V rms
    S_carga = V**2 / (8 + 12j).conjugate()
    S_fuente_v = complex(2500, -400)
    return {'Is rms [A]': ((S_carga - S_fuente_v) / V).conjugate()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
