"""Problema 15.48 (Alexander y Sadiku, 3.ª ed., sección 15.5): inversas obtenidas como convoluciones.

a) 4/(s² + 2s + 5)² = [2/((s + 1)² + 4)]², así que f = (e^(−t)sen 2t) ∗ (e^(−t)sen 2t); b)
2s/((s + 1)(s² + 4)) = [1/(s + 1)]·[2s/(s² + 4)], así que f = e^(−t) ∗ 2cos 2t. La integral de convolución se
calcula numéricamente en t = 1 s y coincide con la inversa por fracciones parciales, que da las respuestas en texto.
"""

import itertools
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.signal import residue

# Cada inciso: (numerador, denominador) de F(s), para la comprobación.
TRANSFORMADAS = {
    'a': ([4], np.polymul([1, 2, 5], [1, 2, 5])),
    'b': ([2, 0], np.polymul([1, 1], [1, 0, 4])),
}


def seno(t):
    """e^(−t)sen 2t·u(t), inversa de 2/((s + 1)² + 4)."""
    return np.exp(-t) * np.sin(2 * t) * (t >= 0)


def exponencial(t):
    """e^(−t)u(t), inversa de 1/(s + 1)."""
    return np.exp(-t) * (t >= 0)


def coseno(t):
    """2cos 2t·u(t), inversa de 2s/(s² + 4)."""
    return 2 * np.cos(2 * t) * (t >= 0)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(t)': r'$0.25e^{-t}\sin(2t) - 0.5te^{-t}\cos(2t)$',
        'a) f(1)': convolucion(seno, seno, 1.0),
        'b) f(t)': r'$-0.4e^{-t} + 0.4\cos(2t) + 0.8\sin(2t)$',
        'b) f(1)': convolucion(exponencial, coseno, 1.0),
    }


def comprobar():
    """f(1) por la inversa de F(s) en fracciones parciales, con los residuos."""
    resultado = {}
    for inciso, (num, den) in TRANSFORMADAS.items():
        r, p, e, _ = fracciones(num, den)
        resultado[f'{inciso}) f(1) por fracciones parciales'] = inversa(r, p, e, 1.0)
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
