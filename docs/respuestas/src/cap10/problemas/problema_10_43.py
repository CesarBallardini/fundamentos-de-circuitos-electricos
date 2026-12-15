"""Problema 10.43 (Alexander y Sadiku, 3.ª ed., sección 10.4): superposición con fuentes de corriente y de tensión.

Figura 10.88: con ω = 2 rad/s: fuente de 5 cos(2t + 10°) A que entra en el nodo A; de A a tierra un inductor de
4 H; de A al nodo B un capacitor de 1/8 F y 3 Ω (corriente ix, de B hacia A), y en B una fuente de
10 cos(2t − 60°) V.

Impedancias j8 Ω y 3 − j4 Ω. Con la fuente de tensión en corto, la de corriente se reparte entre j8 Ω y
3 − j4 Ω, y la parte que va por la rama de 3 Ω circula de A hacia B: ix' = −Is·j8/(j8 + 3 − j4). Con la de
corriente abierta, ix'' = Vs/(3 − j4 + j8). Ix = ix' + ix''.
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
    w = 2.0  # rad/s
    Is = cmath.rect(5, math.radians(10))
    Vs = cmath.rect(10, math.radians(-60))
    ZL = 1j * w * 4  # j8 Ω
    Zr = 3 + 1 / (1j * w / 8)  # 3 − j4 Ω
    Ix1 = -Is * ZL / (ZL + Zr)  # sólo la fuente de corriente: divisor de corriente
    Ix2 = Vs / (Zr + ZL)  # sólo la fuente de tensión
    Ix = Ix1 + Ix2
    return {
        'Ix [A]': Ix,
        'ix(t) [A]': senoide((Ix, w)),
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
