"""Problema 14.63 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasaaltas activo H = −100s/(s + 10).

Amplificador inversor con Ri y C en serie a la entrada y Rf en la realimentación:
H = −Rf/(Ri + 1/sC) = −(Rf/Ri)·s/(s + 1/RiC). Con C = 1 µF, 1/RiC = 10 da Ri = 100 kΩ y Rf/Ri = 100 da
Rf = 10 MΩ. H(s) del diseño se escribe con los coeficientes −RfC·s/(RiC·s + 1).
"""

import sys

import numpy as np


def numero(x):
    r"""Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8})."""
    if abs(x) < 1e-12:
        return '0'
    mantisa, _, exponente = f'{x:.4g}'.partition('e')
    return rf'{mantisa}\times 10^{{{int(exponente)}}}' if exponente else mantisa


def polinomio(c):
    """El polinomio en s de coeficientes c (del de mayor grado al independiente), en KaTeX."""
    partes = []
    for i, x in enumerate(c):
        k = len(c) - 1 - i  # grado del término
        if x == 0:
            continue
        potencia = '' if k == 0 else 's' if k == 1 else f's^{{{k}}}'
        modulo = '' if abs(x) == 1 and k > 0 else numero(abs(x))
        separador = ' ' if modulo.endswith('}') and potencia else ''
        signo = ('-' if x < 0 else '') if not partes else ('- ' if x < 0 else '+ ')
        partes.append(f'{signo}{modulo}{separador}{potencia}')
    return ' '.join(partes) if partes else '0'


def fraccion(num, den):
    """num/den en KaTeX, con el denominador mónico y los coeficientes redondeados a 12 cifras."""
    num, den = ([float(f'{x / den[0]:.12g}') for x in p] for p in (num, den))
    signo = '-' if all(x <= 0 for x in num) else ''
    if signo:
        num = [-x for x in num]
    return rf'${signo}\frac{{{polinomio(num)}}}{{{polinomio(den)}}}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C, polo, ganancia = 1e-6, 10.0, 100.0
    Ri = 1 / (polo * C)
    Rf = ganancia * Ri
    return {
        'Ri [Ω]': Ri,
        'Rf [Ω]': Rf,
        'C [F]': C,
        'H(s) del diseño': fraccion(np.array([-Rf * C, 0.0]), np.array([Ri * C, 1.0])),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
