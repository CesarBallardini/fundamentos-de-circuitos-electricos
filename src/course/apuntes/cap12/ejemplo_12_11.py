"""Ejemplo 12.11 (Alexander y Sadiku, 3.ª ed., sección 12.9, pp. 529–530): un Y-Δ a 60 Hz.

Figura 12.27: fuente en estrella de 100 V (abc), líneas de 1 Ω y delta de 100 Ω en serie con 0.2 H por rama,
a 60 Hz. Por fase: ZΔ = 100 + jω0.2, Ia = Van/(1 + ZΔ/3); la tensión de fase de la carga, Ia·ZΔ/3, multiplicada
por √3∠30° da VAB; IAB = VAB/ZΔ e IAC = −ICA = −IAB∠120°.

Respuesta del libro: IaA = 2.35∠−36.2° A, VAB = 169.9∠30.81° V, IAC = 1.357∠−66.2° A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    z_d = 100 + 1j * 2 * math.pi * 60 * 0.2
    ia = fasor(100, 0) / (1 + z_d / 3)  # equivalente por fase, con la delta en estrella
    vab = ia * z_d / 3 * fasor(math.sqrt(3), 30)
    iab = vab / z_d
    return {'IaA [A]': ia, 'VAB [V]': vab, 'IAC [A]': -iab * fasor(1, 120)}


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
