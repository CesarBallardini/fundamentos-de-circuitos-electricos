"""Ejemplo 2.16 (Alexander y Sadiku, 3.ª ed., sección 2.8, pp. 59–60): tres lámparas y una batería de 9 V.

Figura 2.56: la lámpara de 20 W está en paralelo con la batería; las de 15 W y 10 W, en serie entre sí, forman la
otra rama. Sin conocer ninguna resistencia, la potencia total da la corriente de la batería, I = Σp/9; la lámpara
de 20 W tiene los 9 V, así que I1 = 20/9; la rama serie lleva el resto (LCK), y cada resistencia sale de R = p/I².

Respuesta del libro (corregida, véase la errata en los apuntes): I = 5 A, I1 = 2.222 A, I2 = 2.778 A,
R1 = 4.05 Ω, R2 = 1.944 Ω, R3 = 1.296 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = 9.0  # batería, V
    p1, p2, p3 = 20.0, 15.0, 10.0  # lámparas, W
    I_total = (p1 + p2 + p3) / V  # la batería entrega toda la potencia
    I1 = p1 / V  # la lámpara de 20 W tiene los 9 V
    I2 = I_total - I1  # LCK
    return {
        'I [A]': I_total,
        'I1 [A]': I1,
        'I2 [A]': I2,
        'R1 [Ω]': p1 / I1**2,
        'R2 [Ω]': p2 / I2**2,
        'R3 [Ω]': p3 / I2**2,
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
