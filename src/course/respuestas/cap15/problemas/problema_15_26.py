"""Problema 15.26 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): valores inicial y final con polos a la derecha.

a) F(s) = (s² + 3)/(s³ + 4s² + 6) y b) F(s) = (s² − 2s + 1)/((s − 2)(s² + 2s + 4)). Valor inicial: F es
estrictamente propia, así que lim s·F(s) con s → ∞ existe (1 en los dos). Valor final: antes de aplicar el teorema
se buscan los polos (los de a, con numpy.roots). En los dos hay polos con parte real positiva: f(t) crece sin
límite y no hay valor final, aunque s·F(s) tienda a 0 con s → 0.
"""

import sys

import numpy as np

# Cada inciso: (N, D) de F(s) = N/D.
FUNCIONES = {
    'a': ([1, 0, 3], [1, 4, 0, 6]),
    'b': ([1, -2, 1], np.polymul([1, -2], [1, 2, 4])),
}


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
    resultado = {}
    for inciso, (num, den) in FUNCIONES.items():
        resultado[f'{inciso}) f(0+)'] = valor_inicial(num, den)
        resultado[f'{inciso}) f(∞)'] = valor_final(num, den)
        resultado[f'{inciso}) polos'] = polos_texto(den)
    return resultado


def comprobar():
    """s·F(s) cerca de s = ∞ y de s = 0, los límites que toman los teoremas."""
    resultado = {}
    for inciso, (num, den) in FUNCIONES.items():
        for s in (1e6, 1e-6):
            resultado[f'{inciso}) s·F(s) en {s:g}'] = s * np.polyval(num, s) / np.polyval(den, s)
    return resultado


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
