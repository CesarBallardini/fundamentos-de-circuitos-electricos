"""Problema de práctica 9.13 (Alexander y Sadiku, 3.ª ed., sección 9.8, p. 397): un atraso de 90° con dos etapas RC.

Figura 9.34: dos etapas de 10 Ω en serie y −j10 Ω en derivación, con la salida sobre el segundo capacitor.
Z = −j10 ∥ (10 − j10) es lo que ve el nodo intermedio V1; V1/Vi = Z/(10 + Z) y Vo/V1 = −j10/(10 − j10).
Con 10 V eficaces en la entrada, Vo = 10·|Vo/Vi| V eficaces.

Respuesta del libro: un diseño representativo es el de la figura 9.34; 3.33 V eficaces.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    R, Zc = 10.0, -10j
    Z = Zc * (R + Zc) / (Zc + R + Zc)  # 2 − j6 Ω
    H1 = Z / (R + Z)
    H2 = Zc / (R + Zc)
    return {'Z [Ω]': Z, 'V1/Vi': H1, 'Vo/V1': H2, 'Vo/Vi': H1 * H2, 'Vo [V]': 10 * abs(H1 * H2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
