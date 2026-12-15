"""Problema 17.61 (Alexander y Sadiku, 3.ª ed., sección 17.6): serie a partir de espectros de amplitud y fase dados.

Las gráficas dan la cd, 6, y An∠φn = 4∠−50°, 2∠−35°, 1∠−25° y 0.5∠−20° en ω = 1, 2, 3 y 4 rad/s. Con la forma
de amplitud y fase (17.10), an = An cos φn y bn = −An sen φn; Frms = sqrt(A0² + Σ An²/2).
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
    A = np.array([4, 2, 1, 0.5])  # amplitudes de n = 1…4
    phi = np.radians([-50, -35, -25, -20])
    return {
        'a) f(t)': '6 + 4 cos(t − 50°) + 2 cos(2t − 35°) + cos(3t − 25°) + 0.5 cos(4t − 20°)',
        'a1…a4': limpio(A * np.cos(phi)),
        'b1…b4': limpio(-A * np.sin(phi)),
        'b) Frms': float(np.sqrt(6**2 + np.sum(A**2) / 2)),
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
