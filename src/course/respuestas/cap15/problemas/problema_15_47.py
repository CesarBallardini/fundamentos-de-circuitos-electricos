"""Problema 15.47 (Alexander y Sadiku, 3.ª ed., sección 15.5): respuesta al impulso y al escalón.

H(s) = s/((s + 1)(s + 2)). a) La respuesta al impulso h(t) es la inversa de H(s). b) La respuesta al escalón es
la inversa de Y = H(s)·(1/s) = 1/((s + 1)(s + 2)), que equivale a h(t) ∗ u(t): se comprueba integrando la h(t) de a)
de 0 a 1 s.
"""

import itertools
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.signal import residue

# Cada inciso: [(numerador, denominador, retardo)], un término racional por retardo.
TERMINOS = {
    'a': [
        ([1, 0], np.polymul([1, 1], [1, 2]), 0),
    ],
    'b': [
        ([1], np.polymul([1, 1], [1, 2]), 0),
    ],
}


def valor(terminos, t):
    """f(t): cada término racional, invertido por fracciones parciales, retardado y multiplicado por u(t − T)."""
    total = 0.0
    for num, den, retardo in terminos:
        if t >= retardo:
            r, p, e, _ = fracciones(num, den)
            total += inversa(r, p, e, t - retardo)
    return total


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    respuesta = {}
    respuesta['a) h(t)'] = r'$-e^{-t} + 2e^{-2t}$'
    respuesta['a) h(1)'] = valor(TERMINOS['a'], 1.0)
    respuesta['b) y(t)'] = r'$e^{-t} - e^{-2t}$'
    respuesta['b) y(1)'] = valor(TERMINOS['b'], 1.0)
    return respuesta


def comprobar():
    """Polos y residuos de cada término (con la potencia, si hay polos repetidos, y la parte entera)."""
    resultado = {}
    for inciso, terminos in TERMINOS.items():
        for j, (num, den, _) in enumerate(terminos):
            cual = (f'{inciso}) ' if inciso else '') + (f'término {j + 1}: ' if len(terminos) > 1 else '')
            r, p, e, k = fracciones(num, den)
            resultado[f'{cual}polos'] = p
            resultado[f'{cual}residuos'] = r
            if max(e) > 1:
                resultado[f'{cual}potencias de los términos r/(s − p)^k'] = e
            if len(k):
                resultado[f'{cual}parte entera'] = k
    resultado['b) y(1) por h ∗ u'] = convolucion(lambda t: valor(TERMINOS['a'], t), lambda t: 1.0, 1.0)
    return resultado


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
