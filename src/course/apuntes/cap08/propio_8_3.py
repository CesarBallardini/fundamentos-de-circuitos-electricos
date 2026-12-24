"""Ejemplo propio 8.3 (apuntes del capítulo 8, sección 8.3): conexión de un banco de capacitores junto a otro.

Datos supuestos: barra de 13.2 kV, 50 Hz; dos bancos de 6 Mvar (estrella con neutro a tierra); el banco 1 cargado
a la cresta de la tensión de fase Vm, el banco 2 descargado; lazo entre bancos de 20 µH y 0.05 Ω. Por fase, C =
Q/(ω·VLL²); el lazo es un RLC serie sin fuente con Ceq = C/2 cargado a Vm, i(0) = 0 y di(0+)/dt = Vm/L:
i = Vm/(ωd·L)·e^(−αt)·sen ωd·t, con su máximo donde tan ωd·t = ωd/α. Tensión final de cada banco Vm/2; la mitad
de la energía se disipa. Reactor: L ≥ (Vm/6 kA)²·Ceq.

Resultado de los apuntes: C = 109.61 µF, di/dt(0+) = 539 A/µs, α = 1250 1/s, ω0 = 30 205 rad/s (4807 Hz),
ζ = 0.041, Z0 = 0.604 Ω, Vm/Z0 = 17.84 kA, pico 16.75 kA a los 50.7 µs, 5.389 kV finales, 6366 J iniciales y
3183 J disipados, L = 176.8 µH (reactor de unos 157 µH) y 1.62 kHz.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    V_LL, f, Q = 13.2e3, 50.0, 6e6  # V, Hz, var
    L, R = 20e-6, 0.05  # H, Ω: el lazo entre los bancos
    w = 2 * math.pi * f
    Vm = math.sqrt(2) * V_LL / math.sqrt(3)
    C = Q / (w * V_LL**2)
    I_nom_pico = math.sqrt(2) * Q / (math.sqrt(3) * V_LL)
    Ceq = C / 2
    alfa = R / (2 * L)
    omega0 = 1 / math.sqrt(L * Ceq)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    Z0 = math.sqrt(L / Ceq)
    t_pico = math.atan(omega_d / alfa) / omega_d  # derivada nula de e^(−αt)·sen ωd·t
    i_pico = Vm / (omega_d * L) * math.exp(-alfa * t_pico) * math.sin(omega_d * t_pico)
    W0 = 0.5 * C * Vm**2
    W_fin = 2 * 0.5 * C * (Vm / 2) ** 2
    L_min = (Vm / 6e3) ** 2 * Ceq
    return {
        'Vm [kV]': Vm / 1e3,
        'C [µF]': C * 1e6,
        'pico nominal [A]': I_nom_pico,
        'di/dt(0+) [A/µs]': Vm / L * 1e-6,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'f0 [Hz]': omega0 / (2 * math.pi),
        'ζ': alfa / omega0,
        'Z0 [Ω]': Z0,
        'Vm/Z0 [kA]': Vm / Z0 / 1e3,
        'i pico [kA]': i_pico / 1e3,
        't del pico [µs]': t_pico * 1e6,
        'tensión final [kV]': Vm / 2 / 1e3,
        'energía inicial [J]': W0,
        'energía disipada [J]': W0 - W_fin,
        'L mínima [µH]': L_min * 1e6,
        'reactor [µH]': (L_min - L) * 1e6,
        'f con el reactor [kHz]': 1 / (2 * math.pi * math.sqrt(L_min * Ceq)) / 1e3,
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
