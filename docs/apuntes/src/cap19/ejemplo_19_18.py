"""Ejemplo 19.18 (Alexander y Sadiku, 3.ª ed., sección 19.9, p. 887): síntesis de un Butterworth de tercer orden.

H(s) = 1/(s³ + 2s² + 2s + 1) con carga de 1 Ω. El denominador se separa en (s³ + 2s) + (2s² + 1); dividiendo por la
parte impar, y22 = (2s² + 1)/(s³ + 2s). La fracción continua de 1/y22 da los elementos desde la carga: 0.5s (L3 en
serie), 1.333s (C2 en derivación) y 1.5s (L1 en serie).

 Respuesta del libro: L3 = 0.5 H, C2 = 1.333 F, L1 = 1.5 H.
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
    k = fraccion_continua([1, 0, 2, 0], [2, 0, 1])  # 1/y22 = (s³ + 2s)/(2s² + 1)
    return {
        'L3 [H]': k[0],
        'C2 [F]': k[1],
        'L1 [H]': k[2],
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
