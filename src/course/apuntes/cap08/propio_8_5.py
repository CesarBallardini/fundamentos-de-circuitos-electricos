"""Ejemplo propio 8.5 (apuntes del capítulo 8, sección 8.6): filtro LC de un enlace de cd ante un escalón de carga.

Datos supuestos: bus de 800 V; inductor de 1 mH en paralelo con Rd = 0.5 Ω entre el bus y la carga; capacitor de
2 mF; la carga toma 100u(t) A. La corriente del inductor obedece al RLC paralelo con fuente de corriente:
α = 1/(2·Rd·C), ω0 = 1/√(LC); desde el reposo, v = L·di/dt = Io/(ωd·C)·e^(−αt)·sen ωd·t es la caída de la
tensión de la carga. Sin Rd la caída máxima es Io·√(L/C); con amortiguamiento crítico, Io/(C·e·ω0).

Resultado de los apuntes: α = 500 1/s, ω0 = 707.1 rad/s, ωd = 500 rad/s, ζ = 0.707; caída máxima 32.24 V a los
1.571 ms; corriente máxima del inductor 104.3 A a los 6.28 ms; 5.000 J disipados en Rd; 70.7 V sin Rd; 26.0 V a
los 1.41 ms con Rd = 0.354 Ω.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    L, Rd, C, Io = 1e-3, 0.5, 2e-3, 100.0  # H, Ω, F, A
    alfa = 1 / (2 * Rd * C)
    omega0 = 1 / math.sqrt(L * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    t_v = math.atan(omega_d / alfa) / omega_d  # máximo de e^(−αt)·sen ωd·t
    caida = Io / (omega_d * C) * math.exp(-alfa * t_v) * math.sin(omega_d * t_v)
    t_i = math.pi / omega_d  # máximo de la corriente del inductor
    Rd_c = 0.5 * math.sqrt(L / C)
    return {
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'ωd [rad/s]': omega_d,
        'ζ': alfa / omega0,
        'caída máxima [V]': caida,
        't de la caída máxima [ms]': t_v * 1e3,
        'vo mínima [V]': 800 - caida,
        'i máxima [A]': Io * (1 + math.exp(-alfa * t_i)),
        't de i máxima [ms]': t_i * 1e3,
        'energía en Rd [J]': 0.5 * L * Io**2,
        'caída sin Rd [V]': Io * math.sqrt(L / C),
        'Rd crítica [Ω]': Rd_c,
        'caída crítica [V]': Io / (C * math.e * omega0),
        't de la caída crítica [ms]': 1 / omega0 * 1e3,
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
