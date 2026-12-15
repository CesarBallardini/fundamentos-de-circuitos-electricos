"""Ejemplo 8.8 (Alexander y Sadiku, 3.ª ed., sección 8.6, pp. 337–339): respuesta escalón de un RLC paralelo.

Una fuente de 4 A en paralelo con el inductor de 20 H (corriente i, hacia abajo); un interruptor que se cierra en
t = 0 los une al nodo n, con 20 Ω (corriente iR), 8 mF (tensión v) y 20 Ω en serie con la fuente 30u(−t) V, todo a
tierra. Antes, i(0) = 4 A y el capacitor está a 15 V por el divisor; después, la fuente de tensión vale cero y los
dos resistores quedan en paralelo: RLC paralelo de 10 Ω con la fuente de 4 A, di(0)/dt = v(0)/L,
i = 4 + A(e^(s2·t) − e^(s1·t)) e iR = v/20 = (L/20)·di/dt.

Respuesta del libro: i(t) = 4 + 0.0655(e^(−0.5218t) − e^(−11.978t)) A; iR(t) = 0.785e^(−11.978t) −
0.0342e^(−0.5218t) A.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i_s, R20, L, C = 4.0, 20.0, 20.0, 8e-3  # A, Ω, H, F
    i0 = i_s  # A: t < 0, la fuente de corriente circula por el inductor
    v0 = 30 * R20 / (R20 + R20)  # V: divisor de la fuente de 30 V
    R = R20 * R20 / (R20 + R20)  # Ω: los dos resistores en paralelo, t > 0
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt(alfa**2 - omega0**2)
    s1, s2 = -alfa - raiz, -alfa + raiz
    di0 = v0 / L
    a = di0 / (s2 - s1)  # i = 4 + a(e^(s2 t) − e^(s1 t))
    return {
        'i(0) [A]': i0,
        'v(0) [V]': v0,
        'di/dt(0) [A/s]': di0,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        's1 [1/s]': s1,
        's2 [1/s]': s2,
        'A [A]': a,
        'i(∞) [A]': i_s,
        'iR, término en s1 [A]': -L * a * s1 / R20,  # iR = (L/20)·di/dt
        'iR, término en s2 [A]': L * a * s2 / R20,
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
