"""Problema 19.95 (Alexander y Sadiku, 3.ª ed., sección 19.9): una escalera LC con una y22 dada.

y22 = (s³ + 5s)/(s⁴ + 10s² + 8): la admitancia vista desde el puerto 2 con el puerto 1 en corto. La fracción continua
de 1/y22 (forma de Cauer) da un cociente k·s en cada paso: 1/y22 = s + (5s² + 8)/(s³ + 5s), 1 H en serie; (s³ +
5s)/(5s² + 8) = 0.2s + …, 0.2 F en derivación; después 25/17 H en serie y 17/40 F en serie hasta el puerto 1.
"""

import sys

import numpy as np


def fraccion_continua(a, b):
    """Los k de la fracción continua de a/b alrededor de s → ∞ (primera forma de Cauer): cada cociente es k·s."""
    k = []
    while np.any(b):
        q, r = np.polydiv(a, b)
        k.append(float(q[0]))
        r = np.trim_zeros(np.where(np.abs(r) <= 1e-9 * np.max(np.abs(a)), 0, r), 'f')  # sin los ceros de adelante
        a, b = b, r
    return k


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    k = fraccion_continua([1, 0, 10, 0, 8], [1, 0, 5, 0])  # 1/y22 = (s⁴ + 10s² + 8)/(s³ + 5s)
    return {
        'L junto al puerto 2 [H]': k[0],
        'C en derivación [F]': k[1],
        'L en serie [H]': k[2],
        'C en serie junto al puerto 1 [F]': k[3],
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
