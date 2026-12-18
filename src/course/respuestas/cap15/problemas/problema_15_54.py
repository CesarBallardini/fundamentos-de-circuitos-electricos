"""Problema 15.54 (Alexander y Sadiku, 3.ª ed., sección 15.6): ecuación subamortiguada con excitación exponencial.

i'' + 4i' + 5i = 2e^(−2t), con i(0) = 0 e i'(0) = 2: (s² + 4s + 5)I − 2 = 2/(s + 2), e
I = (2s + 6)/((s + 2)(s² + 4s + 5)): residuo 2 en −2 y −2(s + 1)/((s + 2)² + 1) del par −2 ± j1.
"""

import math
import sys

import numpy as np
from scipy.signal import residue

I0, DI0 = 0.0, 2.0  # i(0) e i'(0)
NUM = np.polyadd([2], np.polymul([I0, DI0 + 4 * I0], [1, 2]))  # 2 + (s·i(0) + i'(0) + 4i(0))(s + 2)
DEN = np.polymul([1, 4, 5], [1, 2])
# Cada inciso: [(numerador, denominador, retardo)], un término racional por retardo.
TERMINOS = {
    '': [
        (NUM, DEN, 0),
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


def derivada_inicial(r, p, e):
    """Derivada en 0+ de la inversa: cada r·t^(e−1)/(e − 1)!·e^(pt) aporta r·p si e = 1, r si e = 2 y 0 si no."""
    total, escala = 0j, 0.0
    for residuo, polo, potencia in zip(r, p, e, strict=True):
        termino = residuo * (polo if potencia == 1 else (1.0 if potencia == 2 else 0.0))
        total, escala = total + termino, escala + abs(termino)
    # Una suma que se anula deja un residuo de redondeo que no es un dato: va a cero.
    return 0.0 if abs(total.real) < 1e-9 * escala else float(total.real)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    respuesta = {}
    respuesta['i(t)'] = r'$2e^{-2t} - e^{-2t}(2\cos(t) - 2\sin(t))$'
    respuesta['i(1)'] = valor(TERMINOS[''], 1.0)
    return respuesta


def comprobar():
    """Polos y residuos de la solución en s, y sus valores iniciales comparados con las condiciones."""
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
    r, p, e, _ = fracciones(NUM, DEN)
    resultado['i(0) por la condición inicial'] = I0
    resultado['i(0) por la inversa'] = inversa(r, p, e, 0.0)
    resultado["i'(0) por la condición inicial"] = DI0
    resultado["i'(0) por la inversa"] = derivada_inicial(r, p, e)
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
