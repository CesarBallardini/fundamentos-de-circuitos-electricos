"""Problema 15.25 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): valores inicial y final, y la inversa.

F(s) = 5(s + 1)/((s + 2)(s + 3)). a) Por los teoremas: f(0+) = lim s·F(s) con s → ∞ = 5 y, con los polos en
−2 y −3, f(∞) = lim s·F(s) con s → 0 = 0. b) Por fracciones parciales: residuos 5(s + 1)/(s + 3) en −2 y
5(s + 1)/(s + 2) en −3; la f(t) que dan vale lo mismo en t = 0 y tiende a lo mismo (se evalúa en t = 60 s).
"""

import math
import sys

import numpy as np
from scipy.signal import residue

NUM = [5, 5]
DEN = np.polymul([1, 2], [1, 3])  # (s + 2)(s + 3)


def valor_inicial(num, den):
    """Lim s·F(s) con s → ∞ de F = N/D: 0 si D supera a N en dos grados o más; si en uno, N y D principales."""
    return 0.0 if len(den) - len(num) > 1 else float(num[0] / den[0])


def valor_final(num, den):
    """Lim s·F(s) con s → 0, si los polos de s·F(s) están todos a la izquierda; si no, el motivo (texto)."""
    malos = [p for p, m in polos(den) if p.real > 1e-9 or (abs(p.real) <= 1e-9 and (abs(p) > 1e-9 or m > 1))]
    if malos:
        return 'no existe: polo(s) en ' + ', '.join(polo_texto(p) for p in malos)
    return float(num[-1] / den[-2]) if den[-1] == 0 else 0.0  # un polo simple en 0 se cancela con la s


def polos(den):
    """[(polo, multiplicidad)] de D(s), los de Im ≥ 0, ordenados por parte real y después imaginaria."""
    lista = []
    for raiz in np.roots(den):
        for k, (polo, m) in enumerate(lista):
            if abs(raiz - polo) < 1e-6 * max(1.0, abs(polo)):  # una raíz repetida resulta separada por el redondeo
                lista[k] = ((polo * m + raiz) / (m + 1), m + 1)
                break
        else:
            lista.append((raiz, 1))
    lista = [(complex(round(p.real, 12), round(p.imag, 12)), m) for p, m in lista if p.imag >= -1e-9]
    return sorted(lista, key=lambda x: (x[0].real, x[0].imag))


def polo_texto(p):
    """«−2», «0.1607 ± j1.167»: 4 cifras, con el signo menos tipográfico."""
    texto = f'{p.real:.4g}' if p.imag == 0 else f'{p.real:.4g} ± j{p.imag:.4g}'
    return texto.replace('-', '−')


def polos_texto(den):
    """Los polos de D(s) en texto, con su multiplicidad."""
    nombres = {1: '', 2: ' (doble)', 3: ' (triple)'}
    return ', '.join(polo_texto(p) + nombres[m] for p, m in polos(den))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r, p, e, _ = fracciones(NUM, DEN)
    return {
        'a) f(0+)': valor_inicial(NUM, DEN),
        'a) f(∞)': valor_final(NUM, DEN),
        'b) f(t)': r'$-5e^{-2t} + 10e^{-3t}$',
        'b) f(0+) y f(∞) de f(t)': [inversa(r, p, e, 0.0), inversa(r, p, e, 60.0)],
    }


def comprobar():
    """Polos y residuos de F(s)."""
    r, p, _, _ = fracciones(NUM, DEN)
    return {'b) polos': p, 'b) residuos': r}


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
