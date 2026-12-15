"""Problema 10.44 (Alexander y Sadiku, 3.ª ed., sección 10.4): dos fuentes de frecuencias distintas.

Figura 10.89: fuente is = 12 cos(6t + 10°) A que entra en el nodo A; de A a tierra 16 Ω (tensión vx); de A al
nodo B 20 Ω y 5 H en serie, y en B la fuente vs = 50 sen 2t V.

Con ω = 6 rad/s (vs en corto), Vx = Is·[16 ∥ (20 + j30)]; con ω = 2 rad/s (is abierta), vs = 50∠−90° V y
Vx = Vs·16/(36 + j10). Las dos respuestas se suman en el tiempo.
"""

import cmath
import math
import sys


def numero(x):
    """El número x con 4 cifras significativas, como lo escribe KaTeX (una potencia de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return rf'{mantisa}\times 10^{{{int(exponente)}}}'
    return texto


def coseno(fasor, omega):
    """El término |X|cos(ωt + ∠X) del fasor X (valor pico, referencia coseno), en KaTeX."""
    if omega == 1:
        variable = 't'
    elif omega >= 1e4 and math.log10(omega).is_integer():
        variable = f'10^{{{int(math.log10(omega))}}}t'
    else:
        variable = f'{numero(omega)}t'
    fase = math.degrees(cmath.phase(fasor))
    fase = 180.0 if fase <= -180.0 + 1e-9 else round(fase, 10)  # el ángulo en (−180°, 180°]
    if abs(fase) >= 1e-9:
        signo = '-' if fase < 0 else '+'
        variable = rf'{variable} {signo} {numero(abs(fase))}^\circ'
    amplitud = numero(abs(fasor))
    return rf'{"" if amplitud == "1" else amplitud}\cos({variable})'


def senoide(*terminos, constante=0.0):
    """La función del tiempo constante + Σ|X|cos(ωt + ∠X) en KaTeX, entre signos de dólar; terminos: (X, ω)."""
    partes = [numero(constante)] if abs(constante) > 1e-12 else []
    partes += [coseno(x, omega) for x, omega in terminos if abs(x) > 1e-12]
    return '$' + ' + '.join(partes) + '$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(12, math.radians(10))
    Vs = -50j  # 50 sen 2t = 50 cos(2t − 90°)
    Zr = 20 + 1j * 6 * 5  # 20 Ω y 5 H a ω = 6 rad/s
    Vx6 = Is / (1 / 16 + 1 / Zr)  # sólo is: 16 Ω en paralelo con la rama
    Vx2 = Vs * 16 / (16 + 20 + 1j * 2 * 5)  # sólo vs: divisor de tensión a ω = 2 rad/s
    return {
        'vx(t) [V]': senoide((Vx6, 6), (Vx2, 2)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
