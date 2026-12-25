"""Problema de práctica 12.11 (Alexander y Sadiku, 3.ª ed., sección 12.9, p. 530): un Y-Y balanceado a 100 Hz.

Figura 12.29: fuentes en estrella de 120∠60°, 120∠−60° y 120∠180° V (secuencia abc); cada línea, 2 Ω en serie con
1.6 mH; cada fase de la carga, 10 Ω en serie con 10 mH; f = 100 Hz. Por fase: Zℓ = 2 + j1.0053 Ω,
ZL = 10 + j6.2832 Ω, Ia = Van/(Zℓ + ZL), IbB = Ia∠−120° y VAN = Ia·ZL.

Respuesta del libro: VAN = 100.9∠60.87° V, IbB = 8.547∠−91.27° A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 2 * math.pi * 100
    zl, zc = 2 + 1j * w * 1.6e-3, 10 + 1j * w * 10e-3
    ia = fasor(120, 60) / (zl + zc)
    return {'Ia [A]': ia, 'IbB [A]': ia * fasor(1, -120), 'VAN [V]': ia * zc}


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
