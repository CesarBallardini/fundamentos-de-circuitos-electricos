"""Ejemplo 17.2 (Alexander y Sadiku, 3.ª ed., sección 17.2, p. 763): rampa de 0 a 1 y cero, T = 2 s: espectros.

Figura 17.7: f = t en 0 < t < 1 y 0 en 1 < t < 2 (T = 2 s, ω0 = π). Con las integrales de (17.15):
a0 = 1/4, an = ((−1)^n − 1)/(n²π²) y bn = (−1)^(n+1)/(nπ). El fasor An∠φn = an − j·bn está en el tercer cuadrante
para n impar; el libro da los ángulos entre 0° y 360°, como aquí.

Respuesta del libro: a0 = 1/4, an = [(−1)^n − 1]/(n²π²), bn = (−1)^(n+1)/(nπ); A1 = 0.3773,
φ1 = 180° + tan⁻¹(π/2) = 237.5°, φ3 = 258.0°, φ5 = 262.7° (la figura 17.8b rotula 237.8°: errata).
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
    n = np.arange(1, 6)
    an = ((-1.0) ** n - 1) / (n * np.pi) ** 2
    bn = (-1.0) ** (n + 1) / (n * np.pi)
    fasores = an - 1j * bn
    return {
        'a0': 0.25,
        'a1…a5': limpio(an),
        'b1…b5': limpio(bn),
        'A1…A5': limpio(np.abs(fasores)),
        'φ1, φ3, φ5 [°]': limpio(np.degrees(np.angle(fasores[::2])) % 360),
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
