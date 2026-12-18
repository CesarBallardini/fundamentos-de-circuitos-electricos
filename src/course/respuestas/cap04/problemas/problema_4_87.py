"""Problema 4.87 (Alexander y Sadiku, 3.ª ed., sección 4.10): transductor medido con un amperímetro.

Un transductor (fuente Is con Rs en paralelo) se mide con un amperímetro de 20 Ω (9.975 mA) y luego con 2 kΩ
agregados en serie con el amperímetro (9.876 mA): i = Is·Rs/(Rs + Rm) con Rm = 20 Ω y 2020 Ω da dos ecuaciones en
Is y Rs. En b), con 4 kΩ, Rm = 4020 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i1, i2 = 9.975e-3, 9.876e-3  # lecturas con Rm = 20 Ω y 2020 Ω
    rs = (i2 * 2020.0 - i1 * 20.0) / (i1 - i2)  # i1(Rs + 20) = i2(Rs + 2020)
    i_s = i1 * (rs + 20.0) / rs
    return {
        'a) Is [mA]': i_s * 1e3,
        'a) Rs [kΩ]': rs / 1e3,
        'b) lectura con 4 kΩ [mA]': i_s * rs / (rs + 4020.0) * 1e3,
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
