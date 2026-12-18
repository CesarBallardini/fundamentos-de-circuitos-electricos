"""Problema 1.27 (Alexander y Sadiku, 3.ª ed., sección 1.7): carga, energía y costo de cargar una batería.

Una batería se carga con 3 A durante 4 h, con una tensión v = 10 + t/2 V (t en horas). La carga es q = I·t; la
energía, W = ∫₀⁴ v·I dt = 3[10t + t²/4]₀⁴ Wh, y el costo, W por 9 centavos el kWh.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_carga = 3.0  # A
    horas = 4.0  # h
    q = I_carga * horas * 3600.0  # C
    W_wh = I_carga * (10 * horas + horas**2 / 4)  # Wh, ∫₀⁴ (10 + t/2)·3 dt
    return {'a) q [C]': q, 'b) W [kJ]': W_wh * 3600.0 / 1e3, 'c) costo [centavos]': W_wh / 1e3 * 9.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
