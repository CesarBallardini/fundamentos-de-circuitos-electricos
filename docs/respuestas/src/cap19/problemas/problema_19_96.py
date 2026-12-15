"""Problema 19.96 (Alexander y Sadiku, 3.ª ed., sección 19.9): un pasabajas de Butterworth de cuarto orden.

H(s) = 1/(s⁴ + 2.613s³ + 3.414s² + 2.613s + 1). Como en el ejemplo 19.18 (fuente ideal, carga de 1 Ω), H = −y21/(1 +
y22), con y22 = parte par/parte impar del denominador: (s⁴ + 3.414s² + 1)/(2.613s³ + 2.613s). Su fracción continua da,
desde la carga, C4 en derivación, L3 en serie, C2 en derivación y L1 en serie.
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
    k = fraccion_continua([1, 0, 3.414, 0, 1], [2.613, 0, 2.613, 0])  # y22 = parte par/parte impar
    return {
        'L1 (serie, junto a la fuente) [H]': k[3],
        'C2 (derivación) [F]': k[2],
        'L3 (serie) [H]': k[1],
        'C4 (derivación, junto a la carga) [F]': k[0],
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
