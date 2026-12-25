"""Problema de práctica 13.7 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 578): datos de placa de un ideal.

Transformador ideal de 3 300/110 V con 3 A en el primario. n = V2/V1, S = V1 I1 = V2 I2. Comprobación: la potencia
con las magnitudes del secundario y los amperes-vuelta por cada vuelta del secundario.

Respuesta del libro: a) n = 1/30, b) 9.9 kVA, c) 90 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2, I1 = 3300.0, 110.0, 3.0  # V, V, A
    n = V2 / V1
    S = V1 * I1
    I2 = I1 / n
    return {
        'n': n,
        'N1/N2': 1 / n,
        'S [kVA]': S / 1000,
        'I2 [A]': I2,
        'S con el secundario [kVA]': V2 * I2 / 1000,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
