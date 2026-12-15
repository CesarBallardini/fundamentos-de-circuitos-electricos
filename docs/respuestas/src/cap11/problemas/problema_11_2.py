"""Problema 11.2 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia promedio de cada elemento.

Fasores de pico. La fuente de 2∠0° A inyecta en el nodo b; de b bajan un resistor de 5 Ω y la rama del
inductor de j1 Ω en serie con el capacitor de −j4 Ω (que pasa por el nodo a). Vb = Is·[5 ∥ (j1 − j4)]; cada
elemento absorbe ½Re(V I*): el inductor y el capacitor, nada.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = 2.0  # A, pico
    R, ZL, ZC = 5.0, 1j, 1 / (1j * 0.25)  # Ω: 5 Ω, j1 Ω y −j4 Ω
    Z_rama = ZL + ZC  # inductor y capacitor en serie, de b a tierra por a
    Vb = Is * R * Z_rama / (R + Z_rama)
    I_rama = Vb / Z_rama
    return {
        'P fuente, entregada [W]': 0.5 * (Vb * Is).real,
        'P 5 Ω [W]': 0.5 * abs(Vb) ** 2 / R,
        'P inductor [W]': 0.5 * abs(I_rama) ** 2 * ZL.real,
        'P capacitor [W]': 0.5 * abs(I_rama) ** 2 * ZC.real,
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
