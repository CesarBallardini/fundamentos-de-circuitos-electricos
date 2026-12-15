"""Ejemplo 17.8 (Alexander y Sadiku, 3.ª ed., sección 17.5, p. 780): potencia promedio con tres componentes.

Figura 17.26: la fuente de corriente i = 2 + 10 cos(t + 10°) + 6 cos(3t + 35°) A alimenta 10 Ω en paralelo
con 2 F. Z(ω) = 10/(1 + j20ω) y V = Z·I en cada frecuencia; la potencia es la suma de las de cada componente,
P = Vcd·Icd + Σ (1/2)Re(Vn·In∗).

Respuesta del libro: v = 20 + 4.994 cos(t − 77.14°) + 0.9999 cos(3t − 54.05°) V; P = 40 + 1.247 + 0.05 = 41.5 W
(errata: esas sumas dan 41.30 W).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    corrientes = [(2, 0, 0), (10, 1, 10), (6, 3, 35)]  # amplitud [A], ω [rad/s], fase [°]
    v = [i * 10 / (1 + 20j * w) * cmath.exp(1j * math.radians(th)) for i, w, th in corrientes]
    fases_i = [cmath.exp(1j * math.radians(th)) * i for i, _, th in corrientes]
    p = v[0].real * fases_i[0].real + sum(
        0.5 * (vn * i.conjugate()).real for vn, i in zip(v[1:], fases_i[1:], strict=True)
    )
    return {
        'Vdc [V]': v[0].real,
        'V1 amplitud [V]': abs(v[1]),
        'V1 fase [°]': math.degrees(cmath.phase(v[1])),
        'V3 amplitud [V]': abs(v[2]),
        'V3 fase [°]': math.degrees(cmath.phase(v[2])),
        'P [W]': p,
    }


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
