"""Ejemplo 17.12 (Alexander y Sadiku, 3.ª ed., sección 17.7, pp. 789–790): la onda cuadrada, como con PSpice.

La onda cuadrada de la figura 17.1 (0 a 1 V, T = 2 s, f0 = 0.5 Hz) sobre 1 Ω. Su serie en la forma de seno y
ángulo de PSpice es 1/2 + Σ (2/(nπ)) sen(nπt + 0°) con n impar: An = 2/(nπ) y ψn = 0°. El .cir simula seis
períodos y, en el último, mide la cd y An = (2/T)∫v sen nω0t dt (la parte en coseno es nula).

Respuesta del libro: según su tabla de PSpice, cd 0.4990, A1 = 0.6366, A3 = 0.2122, A5 = 0.1273, A7 = 0.09088, y
armónicas pares de 2.0·10⁻³, un error numérico (la cuadrada no las tiene); ψn = −90° (errata: es 0°).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    salida = {'f0 [Hz]': 0.5, 'cd [V]': 0.5}
    for n in (1, 3, 5, 7):
        salida[f'A{n} [V]'] = 2 / (n * math.pi)
    salida['ψn [°]'] = 0.0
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
