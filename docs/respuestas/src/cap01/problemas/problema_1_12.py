"""Problema 1.12 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga acumulada con una corriente por tramos.

La corriente vale 3t A entre 0 y 6 s, 18 A entre 6 y 10 s, −12 A entre 10 y 15 s y 0 después; la carga parte de
cero. q(t) = ∫₀ᵗ i dτ tramo por tramo: una parábola, dos rectas que arrancan en la carga del quiebre anterior y una
constante. El problema pide el gráfico; se da q(t) por tramos y sus valores en los quiebres, que lo definen.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    q6 = 3 * 6**2 / 2  # ∫₀⁶ 3t dt, C
    q10 = q6 + 18 * (10 - 6)  # C
    q15 = q10 - 12 * (15 - 10)  # C
    q_t = f'$1.5t^2$ C en 0–6 s, ${q6:g}+18(t-6)$ C en 6–10 s, ${q10:g}-12(t-10)$ C en 10–15 s, {q15:g} C en 15–20 s'
    return {'q(t)': q_t, 'q(6 s) [C]': q6, 'q(10 s) [C]': q10, 'q(15 s) [C]': q15}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
