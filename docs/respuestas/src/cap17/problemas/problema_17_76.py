"""Problema 17.76 (Alexander y Sadiku, 3.ª ed., sección 17.8): R para que la salida lleve el 70 % de la potencia.

vs = pulsos de 10 V durante 1 s de cada 2 s = 5 + Σ 20/(nπ) sen nπt (n impar), aplicados a 1 H en serie con
10 Ω ∥ R; vo está sobre el paralelo Rp, H = Rp/(Rp + jω). La potencia de la señal es el valor medio de v²: la de vs
es 50 V²; la de vo, 25 + Σ (200/(n²π²))·Rp²/(Rp² + n²π²) = 50 − 50 tanh(Rp/2)/Rp, con Σ 1/(n²π² + a²) =
tanh(a/2)/(4a) para n impar. Se pide 0.7·50 = 35 V², y R = 10Rp/(10 − Rp). Cualquier R mayor que la mínima cumple.
"""

import math
import sys

from scipy.optimize import brentq


def potencia(rp):
    """Valor medio de vo² con Rp = 10 ∥ R: 50 − 50 tanh(Rp/2)/Rp."""
    return 50 - 50 * math.tanh(rp / 2) / rp


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rp = brentq(lambda x: potencia(x) - 0.7 * 50, 0.1, 9.99)
    return {'Rp = 10∥R [Ω]': rp, 'R mínima [Ω]': 10 * rp / (10 - rp)}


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
