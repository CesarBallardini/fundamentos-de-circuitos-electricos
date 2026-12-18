"""Problema 15.46 (Alexander y Sadiku, 3.ª ed., sección 15.5): convoluciones con impulso, escalón y exponencial.

x(t) = 2δ(t), y(t) = 4u(t) y z(t) = e^(−2t)u(t). a) y b): la convolución con 2δ(t) sólo multiplica por 2
(propiedad de selección); c) y d): integral de convolución, calculada numéricamente en t = 1 s. Por Laplace, los
productos 2·4/s, 2/(s + 2), 4/(s(s + 2)) y (4/s)(4/s + 1/(s + 2)) dan las respuestas en texto.
"""

import itertools
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.signal import residue

# Cada inciso: el producto de transformadas, (numerador, denominador), para la comprobación.
PRODUCTOS = {
    'a': ([8], [1, 0]),
    'b': ([2], [1, 2]),
    'c': ([4], [1, 2, 0]),
    'd': ([20, 32], [1, 2, 0, 0]),
}


def escalon_y(t):
    """Escalón y(t) = 4u(t)."""
    return 4.0 * (t >= 0)


def exponencial_z(t):
    """Exponencial z(t) = e^(−2t)u(t)."""
    return np.exp(-2 * t) * (t >= 0)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) x ∗ y': r'$8$',
        'a) en t = 1 s': 2 * escalon_y(1.0),
        'b) x ∗ z': r'$2e^{-2t}$',
        'b) en t = 1 s': 2 * exponencial_z(1.0),
        'c) y ∗ z': r'$2 - 2e^{-2t}$',
        'c) en t = 1 s': convolucion(escalon_y, exponencial_z, 1.0),
        'd) y ∗ (y + z)': r'$2 + 16t - 2e^{-2t}$',
        'd) en t = 1 s': convolucion(escalon_y, lambda t: escalon_y(t) + exponencial_z(t), 1.0),
    }


def comprobar():
    """El valor en t = 1 s por la inversa del producto de transformadas, con los residuos."""
    resultado = {}
    for inciso, (num, den) in PRODUCTOS.items():
        r, p, e, _ = fracciones(num, den)
        resultado[f'{inciso}) en t = 1 s por la transformada'] = inversa(r, p, e, 1.0)
    return resultado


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


def fracciones(num, den):
    """Residuos r, polos p, potencia e de cada término r/(s − p)^e y parte entera k de num/den.

    scipy.signal.residue lista un polo repetido seguido, con potencias 1, 2, …; aquí se ordena por polo (parte real
    y después imaginaria, de menor a mayor) y potencia, igual que en la versión de Octave.
    """
    r, p, k = residue(num, den)
    e = []
    for j, polo in enumerate(p):
        repetido = j > 0 and abs(polo - p[j - 1]) < 1e-6 * max(1.0, abs(polo))
        e.append(e[-1] + 1 if repetido else 1)
    orden = sorted(range(len(p)), key=lambda j: (round(p[j].real, 9), round(p[j].imag, 9), e[j]))
    return r[orden], p[orden], np.array(e)[orden], k


def inversa(r, p, e, t):
    """Parte regular de la inversa en t ≥ 0: Σ r·t^(e−1)/(e − 1)!·e^(pt), las fracciones término a término."""
    total, escala = 0j, 0.0
    for residuo, polo, potencia in zip(r, p, e, strict=True):
        termino = residuo * t ** (potencia - 1) / math.factorial(potencia - 1) * np.exp(polo * t)
        total, escala = total + termino, escala + abs(termino)
    # Una suma que se anula (un valor inicial nulo) deja un residuo de redondeo que no es un dato: va a cero.
    return 0.0 if abs(total.real) < 1e-9 * escala else float(total.real)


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
