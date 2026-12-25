"""Problema de práctica 13.8 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 579): ideal 1:4 con los puntos opuestos.

Figura 13.38: fuente de 100∠0° V eficaces y 2 Ω hasta el primario (punto arriba) de un ideal 1:4; el secundario
tiene el punto abajo y alimenta 16 Ω en serie con −j24 Ω, sobre el que se mide Vo (+ arriba). V1 tiene el + en el
punto y V2 en el terminal sin punto: V2 = −4 V1. I1 entra por el punto del primario; I2 sale por el terminal de arriba
del secundario, es decir, entra al devanado por su punto: I2 = −I1/4. Con V2 = (16 − j24) I2 y 100 = 2 I1 + V1.
Comprobación: reflejar la carga al primario, Zent = 2 + (16 − j24)/16, da la misma corriente, y el balance de
potencia compleja cierra sin el transformador.

Respuesta del libro: Vo = 178.9∠116.56° V, S = 2 981.5∠−26.56° VA.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, n = 100.0, 4.0
    Z2 = 16 - 24j
    # 100 = 2 I1 + V1, I1 = −n I2, V1 = −V2/n = −Z2 I2/n  →  100 = −(2n + Z2/n) I2
    I2 = -Vs / (2 * n + Z2 / n)
    I1 = -n * I2
    Vo = -24j * I2
    S = Vs * I1.conjugate()
    return {
        'I2 [A]': I2,
        'I1 [A]': I1,
        'Vo [V]': Vo,
        'S [VA]': S,
        'I1 con la carga reflejada [A]': Vs / (2 + Z2 / n**2),
        'S absorbida por los elementos [VA]': 2 * abs(I1) ** 2 + Z2 * abs(I2) ** 2,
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
