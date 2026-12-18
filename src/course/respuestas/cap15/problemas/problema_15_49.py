"""Problema 15.49 (Alexander y Sadiku, 3.ª ed., sección 15.5): rampa con exponencial y coseno con coseno.

a) t ∗ e^(at)u(t) = ∫ λ·e^(a(t−λ)) dλ de 0 a t, por partes (o la inversa de 1/(s²(s − a))):
(e^(at) − 1 − at)/a², para a ≠ 0 (con a = 0 da t²/2); se comprueba con a = −0.7 en t = 1 s. b) Con las dos funciones
causales, cos t ∗ cos t = ½∫[cos t + cos(2λ − t)] dλ = ½(t·cos t + sen t); se calcula numéricamente en t = 1 s.
"""

import itertools
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.signal import residue

A = -0.7  # valor de muestra de a para la comprobación de a)


def rampa(t):
    """t·u(t)."""
    return t * (t >= 0)


def exponencial(t):
    """e^(at)u(t), con a = A."""
    return np.exp(A * t) * (t >= 0)


def coseno(t):
    """Cos t·u(t)."""
    return np.cos(t) * (t >= 0)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) t ∗ e^(at)u(t)': r'$\frac{e^{at} - 1 - at}{a^{2}}$',
        'b) cos t ∗ cos t': r'$0.5\sin(t) + 0.5t\cos(t)$',
        'b) en t = 1 s': convolucion(coseno, coseno, 1.0),
    }


def comprobar():
    """a) con a = −0.7 en t = 1 s, por la integral y por la fórmula; b) por la inversa de s²/(s² + 1)²."""
    r, p, e, _ = fracciones([1, 0, 0], np.polymul([1, 0, 1], [1, 0, 1]))
    return {
        'a) con a = −0.7, en t = 1 s, por la integral': convolucion(rampa, exponencial, 1.0),
        'a) con a = −0.7, en t = 1 s, por la fórmula': (np.exp(A) - 1 - A) / A**2,
        'b) en t = 1 s por la transformada': inversa(r, p, e, 1.0),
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
