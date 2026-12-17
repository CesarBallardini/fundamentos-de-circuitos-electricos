"""Ejemplo 15.11 (Alexander y Sadiku, 3.ª ed., sección 15.4, pp. 695–696): un par de polos complejos.

H(s) = 20/((s + 3)(s² + 8s + 25)) = A/(s + 3) + (Bs + C)/(s² + 8s + 25): A = 20/10 = 2 por residuo; con s = 0 y
s = 1 resultan C = −10 y B = −2. Con residue, el par −4 ± j3 tiene residuos r y r̄: B = 2 Re r y C = −2 Re(r·p̄). Con
(s + 4)² + 9, h(t) = 2e^(−3t) − 2e^(−4t)cos 3t − (2/3)e^(−4t)sen 3t = 2e^(−3t) − 2.108e^(−4t)cos(3t − 18.43°),
con 2.108 = 2∣r∣ y −18.43° = ∠r − 180°.

Respuesta del libro: A = 2, B = −2, C = −10 y h(t) = [2e^(−3t) − 2.108e^(−4t) cos(3t − 18.43°)]u(t).
"""

import math
import sys

import numpy as np
from scipy.signal import residue

# Cada inciso: [(numerador, denominador, retardo)], un término racional por retardo.
TERMINOS = {
    '': [
        ([20], np.polymul([1, 3], [1, 8, 25]), 0),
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
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    respuesta = {}
    respuesta['h(t)'] = r'2e^(−3t) − 2.108e^(−4t)cos(3t − 18.43°)'
    respuesta['h(1)'] = valor(TERMINOS[''], 1.0)
    r, p, _, _ = fracciones(*TERMINOS[''][0][:2])
    real = np.argmin(abs(p.imag))
    par = np.argmax(p.imag)  # el polo −4 + j3
    respuesta['A'] = float(r[real].real)
    respuesta['B'] = float(2 * r[par].real)
    respuesta['C'] = float(-2 * (r[par] * np.conj(p[par])).real)
    respuesta['amplitud 2∣r∣'] = float(2 * abs(r[par]))
    respuesta['fase ∠r − 180° [°]'] = float(np.degrees(np.angle(r[par])) - 180)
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
