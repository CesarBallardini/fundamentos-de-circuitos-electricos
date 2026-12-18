"""Problema 17.63 (Alexander y Sadiku, 3.ª ed., sección 17.6): espectro de amplitud de la onda f2 de la figura 17.56b.

De la serie del problema 17.35: cd 4/3, an = 2(−1)^n sen(nπ/3)/(nπ), bn = 0 y ω0 = 2π/3. An = ∣an∣ y la fase
es 0° o 180° según el signo de an. Los cinco primeros términos son n = 0…4; el de n = 3 es nulo y su fase no está
definida (se pone 0°).
"""

import sys

import numpy as np


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n = np.arange(1, 5)
    an = 2 * (-1.0) ** n * np.sin(n * np.pi / 3) / (n * np.pi)
    amplitudes = limpio(np.abs(an))
    return {
        'A0': 4 / 3,
        'A1…A4': amplitudes,
        'φ1…φ4 [°]': [180.0 if a and x < 0 else 0.0 for a, x in zip(amplitudes, an, strict=True)],
    }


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
