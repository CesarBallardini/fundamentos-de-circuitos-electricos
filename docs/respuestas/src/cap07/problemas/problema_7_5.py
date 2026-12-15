"""Problema 7.5 (Alexander y Sadiku, 3.ª ed., sección 7.2): corriente de un resistor durante la descarga.

24 V y 2 Ω alimentan, hasta t = 0, el nodo a, del que salen 4 Ω (corriente i) y la rama 5 Ω en serie con 1/3 F.
En régimen la rama del capacitor no lleva corriente: vC(0) es el divisor 4/(2 + 4) de 24 V. Al abrirse la llave,
el capacitor se descarga en 5 + 4 Ω (τ = 9 Ω·1/3 F) y la corriente que vuelve por 4 Ω es i = vC/9.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 1.0 / 3.0  # F
    vC0 = 24.0 * 4.0 / (2.0 + 4.0)
    tau = (5.0 + 4.0) * C
    i0 = vC0 / (5.0 + 4.0)
    return {
        'vC(0) [V]': vC0,
        'τ [s]': tau,
        'i(0+) [A]': i0,
        'i(∞) [A]': 0.0,
        'i(t) [A]': f'${i0:.4g}e^{{-t/{tau:.4g}}}$',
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
