"""Ejemplo 15.12 (Alexander y Sadiku, 3.ª ed., sección 15.5, pp. 699–701): convolución de dos pulsos.

Figura 15.10: x1(t) = 2 entre 0 y 1 s y x2(t) = 1 entre 1 y 3 s. y = x1 ∗ x2 es un trapecio: cero hasta t = 1 s,
sube con pendiente 2 hasta 2 en t = 2 s, se mantiene hasta 3 s y baja a cero en t = 4 s (el soporte va de 0 + 1 a
1 + 3). La integral de convolución se calcula numéricamente.

Respuesta del libro: y(t) = 0 para t < 1, 2t − 2 entre 1 y 2, 2 entre 2 y 3, 8 − 2t entre 3 y 4, 0 para t > 4.
"""

import itertools
import sys

import numpy as np
from scipy.integrate import quad


def pulso_1(t):
    """Primer pulso de la figura 15.10: 2 entre 0 y 1 s."""
    return 2.0 * ((t >= 0) & (t < 1))


def pulso_2(t):
    """Segundo pulso de la figura 15.10: 1 entre 1 y 3 s."""
    return 1.0 * ((t >= 1) & (t < 3))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    return {
        'y(t)': r'trapecio: 0 hasta 1 s, sube a 2 en 2 s, 2 hasta 3 s, baja a 0 en 4 s',
        'y en t = 1, 1.5, 2, 2.5, 3, 3.5, 4 s': [
            convolucion(pulso_1, pulso_2, t, (1,), (1, 3), 0, 1) for t in (1, 1.5, 2, 2.5, 3, 3.5, 4)
        ],
    }


def comprobar():
    """La misma convolución con las funciones en el otro orden (la convolución es conmutativa)."""
    return {
        'y en t = 1, 1.5, 2, 2.5, 3, 3.5, 4 s por la convolución en el otro orden': [
            convolucion(pulso_2, pulso_1, t, (1, 3), (1,), 1, 0) for t in (1, 1.5, 2, 2.5, 3, 3.5, 4)
        ],
    }


def convolucion(x, h, t, cortes_x=(), cortes_h=(), inicio_x=0.0, inicio_h=0.0):
    """(x ∗ h)(t) = ∫ x(λ)·h(t − λ) dλ, con λ desde el comienzo de x hasta t menos el comienzo de h.

    Se integra por tramos entre los saltos de x (cortes_x) y los de h(t − λ) (t menos cada uno de cortes_h).
    """
    a, b = inicio_x, t - inicio_h
    if b <= a:
        return 0.0
    puntos = sorted({a, b, *(c for c in cortes_x if a < c < b), *(t - c for c in cortes_h if a < t - c < b)})
    return sum(
        quad(lambda lam: x(lam) * h(t - lam), p, q, epsabs=1e-12, epsrel=1e-10, limit=200)[0]
        for p, q in itertools.pairwise(puntos)
    )


def numeros(valores):
    """Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero."""
    lista = np.atleast_1d(np.asarray(valores, dtype=complex))
    cero = 1e-9 * float(np.abs(lista).max())  # menor que esto, relativo al mayor, es redondeo
    textos = []
    for z in lista:
        real = z.real if abs(z.real) > cero else 0.0
        imaginaria = z.imag if abs(z.imag) > cero else 0.0
        textos.append(f'{real + 0.0:.6g}' + (f'{imaginaria:+.6g}j' if imaginaria else ''))
    return ', '.join(textos)


def main():
    """Imprime cada magnitud, «nombre = valor unidad», y después las comprobaciones."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in {**resolver(), **comprobar()}.items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else numeros(valor)
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
