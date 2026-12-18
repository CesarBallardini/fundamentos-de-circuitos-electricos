"""Problema 15.24 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): valores inicial y final con un polo doble.

F(s) = (s² + 10s + 6)/(s(s + 1)²(s + 2)). Teorema del valor inicial: f(0+) = lim s·F(s) con s → ∞; como D
tiene dos grados más que N, da 0. Teorema del valor final: f(∞) = lim s·F(s) con s → 0, después de comprobar que
s·F(s) no tiene polos en el semiplano derecho ni en el eje jω (el polo simple en 0 se cancela con la s).
"""

import sys

import numpy as np

NUM = [1, 10, 6]
DEN = np.polymul([1, 0], np.polymul([1, 2, 1], [1, 2]))  # s(s + 1)²(s + 2)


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
    return {'f(0+)': valor_inicial(NUM, DEN), 'f(∞)': valor_final(NUM, DEN), 'polos': polos_texto(DEN)}


def comprobar():
    """s·F(s) cerca de s = ∞ y de s = 0, los límites que toman los teoremas."""
    return {f's·F(s) en {s:g}': s * np.polyval(NUM, s) / np.polyval(DEN, s) for s in (1e6, 1e-6)}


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
