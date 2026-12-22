"""Problema de práctica 4.18 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 160): un puente desequilibrado.

Puente de la figura 4.66: vértices superior t, izquierdo l, derecho r e inferior n; 20 Ω de t a l, 30 Ω de t a r,
60 Ω de l a n y 40 Ω de r a n; la batería de 16 V, con el + en l, une l con r; el galvanómetro (14 Ω) une t con n.

Planteo: Thevenin entre t y n sin el galvanómetro: VTh = vt − vn con dos divisores, RTh = 20 ∥ 30 + 60 ∥ 40; la
corriente del galvanómetro, de t hacia n, es I = VTh/(RTh + 14).

Respuesta del libro: 64 mA.
"""

import sys


def resolver():
    """El equivalente de Thevenin visto por el galvanómetro y su corriente, con la unidad en la clave."""
    v = 16.0  # V, del vértice l (+) al r
    v_t = v * 30 / (20 + 30)  # V, respecto de r
    v_n = v * 40 / (60 + 40)  # V, respecto de r
    r_th = 20 * 30 / (20 + 30) + 60 * 40 / (60 + 40)  # Ω
    v_th = v_t - v_n
    return {
        'VTh [V]': v_th,
        'RTh [Ω]': r_th,
        'I [mA]': v_th / (r_th + 14) * 1e3,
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
