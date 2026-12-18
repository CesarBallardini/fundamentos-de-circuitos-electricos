"""Ejemplo 8.12 (Alexander y Sadiku, 3.ª ed., sección 8.9, pp. 346–348): un pulso en un RLC serie.

Un pulso de 12 V entre 0 y 2 s alimenta 60 Ω en serie, 60 Ω a tierra, y 3 H en serie con 1/27 F (tensión v). Visto
desde el inductor, Thevenin de 6 V (mientras dura el pulso) con 30 Ω: RLC serie de raíces −1 y −9. Entre 0 y 2 s,
v = 6 + A1·e^(−t) + A2·e^(−9t) desde el reposo; después, sin fuente, desde v(2) y dv(2)/dt.

Respuesta del libro: A1 = −6.75 y A2 = 0.75; v(1) = 3.517 V (el libro imprime −3.552: errata), v(2) = 5.086 V,
v(3) = 2.147 V, v(4) = 0.790 V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 60 * 60 / (60 + 60), 3.0, 1 / 27  # Ω (Thevenin), H, F
    v_th = 12 * 60 / (60 + 60)  # V, mientras dura el pulso
    alfa = R / (2 * L)
    raiz = math.sqrt(alfa**2 - 1 / (L * C))
    s1, s2 = -alfa + raiz, -alfa - raiz
    # 0 < t < 2: v(0) = 0 y dv(0)/dt = i(0)/C = 0.
    a1 = (0.0 - s2 * (0.0 - v_th)) / (s1 - s2)
    a2 = (0.0 - v_th) - a1
    v1, v2 = (v_th + a1 * math.exp(s1 * t) + a2 * math.exp(s2 * t) for t in (1.0, 2.0))
    dv2 = s1 * a1 * math.exp(2 * s1) + s2 * a2 * math.exp(2 * s2)
    # t > 2: sin fuente, desde v(2) y dv(2)/dt.
    b1 = (dv2 - s2 * v2) / (s1 - s2)
    b2 = v2 - b1
    v3, v4 = (b1 * math.exp(s1 * (t - 2)) + b2 * math.exp(s2 * (t - 2)) for t in (3.0, 4.0))
    return {'A1 [V]': a1, 'A2 [V]': a2, 'v(1 s) [V]': v1, 'v(2 s) [V]': v2, 'v(3 s) [V]': v3, 'v(4 s) [V]': v4}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
