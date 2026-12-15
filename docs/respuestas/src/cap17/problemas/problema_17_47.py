"""Problema 17.47 (Alexander y Sadiku, 3.ª ed., sección 17.5): corriente de 4 y −2 A sobre 2 kΩ: fracción de cd.

i vale 4 A durante 1 s y −2 A durante 1 s (la figura no da unidades; se toman amperes), sobre 2 kΩ.
Irms² = (4² + 2²)/2 = 10 A² por integración directa, y la cd es (4 − 2)/2 = 1 A. El porcentaje no depende de R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 2e3
    p_total = R * (4**2 + 2**2) / 2  # R·Irms², con Irms² por integración directa
    p_cd = R * ((4 - 2) / 2) ** 2  # la cd de la corriente es su valor medio
    return {'P total [W]': p_total, 'P cd [W]': p_cd, 'fracción de cd [%]': 100 * p_cd / p_total}


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
