"""Ejemplo propio 8.7 (apuntes del capítulo 8, sección 8.7): tensión transitoria de restablecimiento (TTR).

Datos supuestos: barra de 13.2 kV, 50 Hz, Scc = 250 MVA (Ls = 2.2185 mH, sin resistencia de la fuente); del lado
de la barra, 20 nF y 1000 Ω a tierra. El interruptor corta la falla en el cero de corriente, con la fuente en su
cresta Vm. Modelo de cd: con la fuente apagada Ls, C y R quedan en paralelo: α = 1/(2RC), ω0 = 1/√(Ls·C); v(0) = 0,
dv(0)/dt = 0, v(∞) = Vm: v = Vm[1 − e^(−αt)(cos ωd·t + (α/ωd) sen ωd·t)], con el pico Vm(1 + e^(−απ/ωd)) en
t = π/ωd.

Resultado de los apuntes: falla de 15.46 kA de pico; α = 25 000 1/s, ω0 = 150 126 rad/s (23.9 kHz), ζ = 0.167,
ωd = 148 030 rad/s; pico de 17.12 kV (1.588 Vm) a los 21.2 µs, 0.81 kV/µs; con 300 Ω, 1.123 a los 25.2 µs; con
3000 Ω, 1.840 a los 21.0 µs; sin resistencia, 2.000 a los 20.9 µs.
"""

import math
import sys


def pico(resistencia, inductancia, capacidad):
    """Factor de amplitud y tiempo al pico (s) de la TTR con R, Ls y C en paralelo (R = inf: sin amortiguar)."""
    alfa = 0.0 if math.isinf(resistencia) else 1 / (2 * resistencia * capacidad)
    omega_d = math.sqrt(1 / (inductancia * capacidad) - alfa**2)
    t = math.pi / omega_d
    return 1 + math.exp(-alfa * t), t


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    V_LL, f, Scc, C, R = 13.2e3, 50.0, 250e6, 20e-9, 1000.0
    w = 2 * math.pi * f
    Vm = math.sqrt(2) * V_LL / math.sqrt(3)
    Ls = V_LL**2 / Scc / w
    alfa = 1 / (2 * R * C)
    omega0 = 1 / math.sqrt(Ls * C)
    factor, t = pico(R, Ls, C)
    resultado = {
        'falla [kA]': Vm / (w * Ls) / 1e3,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'f0 [kHz]': omega0 / (2 * math.pi) / 1e3,
        'ζ': alfa / omega0,
        'ωd [rad/s]': math.sqrt(omega0**2 - alfa**2),
        'v máxima [kV]': Vm * factor / 1e3,
        'factor de amplitud': factor,
        't del pico [µs]': t * 1e6,
        'velocidad media [kV/µs]': Vm * factor / t * 1e-9,
    }
    for r in (300.0, 3000.0, math.inf):
        nombre = 'sin R' if math.isinf(r) else f'con R = {r:g} Ω'
        factor, t = pico(r, Ls, C)
        resultado[f'factor {nombre}'] = factor
        resultado[f't del pico {nombre} [µs]'] = t * 1e6
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
