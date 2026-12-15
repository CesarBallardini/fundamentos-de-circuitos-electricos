"""Problema 17.73 (Alexander y Sadiku, 3.ª ed., sección 17.8): tres componentes de 640, 644 y 636 kHz sobre 10 Ω.

Las tres frecuencias son distintas (todas múltiplos de 4 kHz): la potencia es la suma de las potencias,
P = Σ Vn²/(2R), con las lecturas tomadas como amplitudes de pico.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    amplitudes = [2, 1, 1]  # V de pico en 640, 644 y 636 kHz
    return {'P [W]': sum(v**2 for v in amplitudes) / (2 * 10)}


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
