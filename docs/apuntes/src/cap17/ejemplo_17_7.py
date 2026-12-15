"""Ejemplo 17.7 (Alexander y Sadiku, 3.ª ed., sección 17.4, pp. 776–777): corriente de la bobina por armónicas.

Figura 17.23: v = 1 + Σ 2(−1)^n/(1 + n²)(cos nt − n sen nt) alimenta 4 Ω en serie con el paralelo de 2 H y
4 Ω (los dos resistores de 2 Ω en serie); io es la corriente de la bobina. Cada armónica de la fuente es el fasor
Vn = an − j·bn = 2(−1)^n(1 + jn)/(1 + n²); el divisor de tensión y la ley de Ohm de la bobina dan
Io = Vn/(4 + j4n), y su ángulo se cancela: io es una suma de cosenos sin desfasaje. En cd, io = 1/4 A.

Respuesta del libro: io = 1/4 + Σ (−1)^n/(2(1 + n²)) cos nt A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    salida = {'io cd [A]': 1 / 4}  # en cd la bobina es un corto: 1 V sobre 4 Ω
    for n in range(1, 5):
        vn = 2 * (-1) ** n * (1 + 1j * n) / (1 + n**2)  # fasor de la armónica n de la fuente
        zl = 2j * n  # bobina de 2 H en ω = n rad/s
        zp = zl * 4 / (zl + 4)  # en paralelo con 4 Ω
        io = vn * zp / (4 + zp) / zl
        salida[f'Io{n} [A]'] = float(io.real)  # la parte imaginaria es nula
    return salida


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
