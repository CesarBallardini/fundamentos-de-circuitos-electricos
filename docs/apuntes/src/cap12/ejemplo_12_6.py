"""Ejemplo 12.6 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 522): potencias de la fuente, la línea y la carga.

El circuito del ejemplo 12.2 (110 V, líneas de 5 − j2 Ω, carga de 10 + j8 Ω por fase). Balanceado: con
Ia = Van/(Zl + Z), la fuente absorbe −3·Van·Ia* (la entrega con signo menos, como la escribe el libro), la carga
3|Ia|²·Z y la línea 3|Ia|²·Zl; las tres suman cero.

Respuesta del libro: Ss = −(2087 + j834.6) VA, SL = 1392 + j1113 VA, Sℓ = 695.6 − j278.3 VA; Ss + Sℓ + SL = 0.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    z_l, z_c = 5 - 2j, 10 + 8j
    van = fasor(110, 0)
    ia = van / (z_l + z_c)
    s_fuente = -3 * van * ia.conjugate()  # absorbida por la fuente: la que entrega, con signo menos
    s_carga = 3 * abs(ia) ** 2 * z_c
    s_linea = 3 * abs(ia) ** 2 * z_l
    suma = round(abs(s_fuente + s_carga + s_linea), 9) + 0.0  # cero salvo el redondeo
    return {
        'S fuente [VA]': s_fuente,
        'S carga [VA]': s_carga,
        'S línea [VA]': s_linea,
        'suma de potencias absorbidas [VA]': suma,
    }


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
