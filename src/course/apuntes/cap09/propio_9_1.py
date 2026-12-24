"""Ejemplo propio 9.1 (apuntes del capítulo 9, sección 9.3): el fasor de la tensión de una barra de 50 Hz.

Datos supuestos: barra A de 132 kV eficaces entre fases, referencia de ángulos, vA = VmA cos ωt; en la barra B
una PMU registra vB = 105.2 sen(ωt + 78°) kV. VmA = √2·132/√3 kV; vB = 105.2 cos(ωt − 12°) kV. El ángulo de VA/VB
es el adelanto de vA; vB(2 ms) se evalúa con el fasor y con la expresión original; VA − VB es la tensión de la
línea, y su amplitud se comprueba muestreando vA(t) − vB(t) en dos períodos.

Resultado de los apuntes: VA = 107.78∠0° kV, VB = 105.2∠−12° kV, vA adelanta 12° (0.667 ms), vB(2 ms) = 96.10 kV,
VA − VB = 22.41∠77.43° kV.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 2 * math.pi * 50
    T = 1 / 50
    VmA = math.sqrt(2) * 132 / math.sqrt(3)  # kV
    VA = fasor(VmA, 0)
    VB = fasor(105.2, 78 - 90)  # 105.2 sen(ωt + 78°) = 105.2 cos(ωt − 12°)
    adelanto = math.degrees(cmath.phase(VA / VB))
    t = 2e-3
    con_fasor = (VB * cmath.exp(1j * omega * t)).real
    con_expresion = 105.2 * math.sin(omega * t + math.radians(78))
    # Amplitud de vA − vB muestreada en dos períodos con las expresiones originales.
    muestras = [k * 2 * T / 20000 for k in range(20001)]
    maximo = max(VmA * math.cos(omega * s) - 105.2 * math.sin(omega * s + math.radians(78)) for s in muestras)
    return {
        'ω [rad/s]': omega,
        'T [ms]': T * 1e3,
        'VA [kV]': VA,
        'VB [kV]': VB,
        'adelanto de vA sobre vB [°]': adelanto,
        'Δt [ms]': adelanto / 360 * T * 1e3,
        'vB(2 ms) con el fasor [kV]': con_fasor,
        'vB(2 ms) con la expresión [kV]': con_expresion,
        'VA − VB [kV]': VA - VB,
        'máximo de vA − vB [kV]': maximo,
    }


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
