"""Ejemplo propio 9.7 (apuntes del capítulo 9, sección 9.8): el transformador desfasador como rotación de fasores.

Datos supuestos: barra A ideal de 107.78∠0° kV; dos líneas a B, Z1 = 9.6 + j32 Ω (80 km, límite 550 A de pico)
y Z2 = 14.4 + j48 Ω (120 km), con un desfasador ideal al comienzo de la línea 2; consumo IL = 1000∠−10° A en B.
I1 = Z2/(Z1 + Z2)·IL − Icirc e I2 = Z1/(Z1 + Z2)·IL + Icirc, con Icirc = VA(e^(jα) − 1)/(Z1 + Z2);
VB = VA − Z1·I1. Los ángulos con |I1| = 550 A y con |I1| = |I2| se hallan por bisección.

Resultado de los apuntes: con α = 0, 600 A y 400 A; con α = 4°, Icirc = 90.07∠18.70° A, I1 = 522.8∠−14.75° A,
I2 = 481.0∠−4.84° A, VB = 99.79∠−8.59° kV; límite en α = 2.55°; reparto igual en α = 5.09° (503.1 A).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    Z1, Z2 = 9.6 + 32j, 14.4 + 48j
    IL = fasor(1000, -10)
    VA = math.sqrt(2) * 132e3 / math.sqrt(3)

    def corrientes(alfa):
        """I1 e I2 con el desfasador en α grados."""
        circulacion = VA * (cmath.exp(1j * math.radians(alfa)) - 1) / (Z1 + Z2)
        return Z2 / (Z1 + Z2) * IL - circulacion, Z1 / (Z1 + Z2) * IL + circulacion

    def biseccion(f, a, b):
        """Raíz de f entre a y b (f cambia de signo)."""
        for _ in range(100):
            m = (a + b) / 2
            a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
        return (a + b) / 2

    I1_0, I2_0 = corrientes(0)
    I1, I2 = corrientes(4)
    alfa_limite = biseccion(lambda a: abs(corrientes(a)[0]) - 550, 0, 10)
    alfa_igual = biseccion(lambda a: abs(corrientes(a)[0]) - abs(corrientes(a)[1]), 0, 10)
    return {
        'I1 con α = 0 [A]': I1_0,
        'I2 con α = 0 [A]': I2_0,
        'VB con α = 0 [kV]': (VA - Z1 * I1_0) / 1e3,
        'Icirc con α = 4° [A]': VA * (cmath.exp(1j * math.radians(4)) - 1) / (Z1 + Z2),
        'I1 [A]': I1,
        'I2 [A]': I2,
        'VB [kV]': (VA - Z1 * I1) / 1e3,
        '|I1| con α = 2° [A]': abs(corrientes(2)[0]),
        '|I1| con α = −2° [A]': abs(corrientes(-2)[0]),
        'α para 550 A [°]': alfa_limite,
        'α con reparto igual [°]': alfa_igual,
        '|I1| = |I2| con reparto igual [A]': abs(corrientes(alfa_igual)[0]),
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
