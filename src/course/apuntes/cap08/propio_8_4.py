"""Ejemplo propio 8.4 (apuntes del capítulo 8, sección 8.5): corriente de conexión de un banco de capacitores.

Datos supuestos: el banco de 6 Mvar, 13.2 kV, 50 Hz del ejemplo propio 8.3, descargado, se conecta a una barra de
Scc = 250 MVA con X/R = 10 cuando la tensión de fase pasa por su cresta Vm. Modelo de cd: RLC serie con Vs = Vm,
v(0) = 0, i(0) = 0; Xs = VLL²/Scc, Ls = Xs/ω, Rs = Xs/10. Desde el reposo, i = Vm/(ωd·Ls)·e^(−αt)·sen ωd·t (máximo
donde tan ωd·t = ωd/α) y v máxima Vm(1 + e^(−απ/ωd)) en t = π/ωd. Con carga residual −Vm, el escalón es 2Vm.

Resultado de los apuntes: Ls = 2.2185 mH, Rs = 0.0697 Ω, α = 15.7 1/s, ω0 = 2027.9 rad/s (322.7 Hz), Z0 = 4.499 Ω,
Vm/Z0 = 2396 A, pico exacto 2367 A a los 0.77 ms, 21.30 kV (1.976 Vm) a los 1.55 ms; con −Vm, 4734 A y 31.8 kV.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    V_LL, f, Q, Scc, XR = 13.2e3, 50.0, 6e6, 250e6, 10.0
    w = 2 * math.pi * f
    Vm = math.sqrt(2) * V_LL / math.sqrt(3)
    C = Q / (w * V_LL**2)
    Xs = V_LL**2 / Scc
    Ls, Rs = Xs / w, Xs / XR
    alfa = Rs / (2 * Ls)
    omega0 = 1 / math.sqrt(Ls * C)
    omega_d = math.sqrt(omega0**2 - alfa**2)
    Z0 = math.sqrt(Ls / C)
    t_i = math.atan(omega_d / alfa) / omega_d
    i_max = Vm / (omega_d * Ls) * math.exp(-alfa * t_i) * math.sin(omega_d * t_i)
    t_v = math.pi / omega_d
    factor = 1 + math.exp(-alfa * t_v)
    return {
        'Ls [mH]': Ls * 1e3,
        'Rs [Ω]': Rs,
        'α [Np/s]': alfa,
        'ω0 [rad/s]': omega0,
        'f0 [Hz]': omega0 / (2 * math.pi),
        'Z0 [Ω]': Z0,
        'Vm/Z0 [A]': Vm / Z0,
        'i máxima [A]': i_max,
        't de i máxima [ms]': t_i * 1e3,
        'v máxima [kV]': Vm * factor / 1e3,
        'v máxima/Vm': factor,
        't de v máxima [ms]': t_v * 1e3,
        'i máxima con −Vm [A]': 2 * i_max,
        'v máxima con −Vm [kV]': (Vm + 2 * Vm * (factor - 1)) / 1e3,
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
