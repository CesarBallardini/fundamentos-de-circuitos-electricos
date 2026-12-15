"""Ejemplo 15.14 (Alexander y Sadiku, 3.ª ed., sección 15.5, pp. 703–705): un pulso en un circuito RL.

Figura 15.21: una fuente de corriente entrega un pulso de 1 A durante 2 s a un resistor de 1 Ω en paralelo con
un inductor de 1 H; io baja por el inductor. Divisor de corriente: H(s) = R/(R + sL) = 1/(s + 1), h(t) = e^(−t).
io = is ∗ h se calcula con la integral de convolución (numérica) y, como comprobación, por Laplace:
Io = (1 − e^(−2s))/(s(s + 1)), con fracciones parciales y desplazamiento en el tiempo.

Respuesta del libro: io(t) = (1 − e^(−t))u(t) − (1 − e^(−(t−2)))u(t − 2) A, que para t > 2 es (e² − 1)e^(−t).
"""

import itertools
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.signal import residue

# Io(s) = (1 − e^(−2s))/(s(s + 1)): dos términos, el segundo retardado 2 s.
TERMINOS = [([1], [1, 1, 0], 0.0), ([-1], [1, 1, 0], 2.0)]


def fuente(t):
    """El pulso is(t): 1 A entre 0 y 2 s."""
    return 1.0 * ((t >= 0) & (t < 2))


def respuesta_impulso(t):
    """La respuesta al impulso del divisor de corriente, e^(−t)u(t) (R = 1 Ω, L = 1 H)."""
    return np.exp(-t) * (t >= 0)


def valor(terminos, t):
    """io(t) por Laplace: cada término invertido con residue, retardado y multiplicado por u(t − T)."""
    total = 0.0
    for num, den, retardo in terminos:
        if t >= retardo:
            r, p, e, _ = fracciones(num, den)
            total += inversa(r, p, e, t - retardo)
    return total


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    resultado = {'io(t)': '(1 − e^(−t))u(t) − (1 − e^(−(t−2)))u(t − 2)'}
    for t in (1, 2, 3):
        resultado[f'io({t}) [A]'] = convolucion(fuente, respuesta_impulso, float(t), (2,))
    return resultado


def comprobar():
    """Io en t = 1, 2 y 3 s por Laplace, con fracciones parciales y desplazamiento en el tiempo."""
    return {f'io({t}) por la transformada [A]': valor(TERMINOS, float(t)) for t in (1, 2, 3)}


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
