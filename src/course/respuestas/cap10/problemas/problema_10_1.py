"""Problema 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2): análisis nodal con un solo nodo.

Figura 10.50: fuente de 2 cos 10t V (nodo a, + arriba), resistor de 1 Ω de a al nodo b (corriente i,
de a hacia b) y, de b a tierra, un capacitor de 1 F, un inductor de 1 H y un resistor de 1 Ω en paralelo.

Con ω = 10 rad/s, el capacitor es −j0.1 Ω y el inductor j10 Ω. La LCK en b, (2 − Vb)/1 = Vb·Yb, con Yb la suma
de las admitancias de los tres elementos en paralelo, da Vb; luego I = (2 − Vb)/1.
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
    w = 10.0  # rad/s
    Yb = 1j * w * 1.0 + 1 / (1j * w * 1.0) + 1 / 1.0  # 1 F, 1 H y 1 Ω en paralelo
    Vb = (2 / 1) / (1 / 1 + Yb)  # nodo b: (2 − Vb)/1 = Vb·Yb
    I_R = (2 - Vb) / 1  # corriente del resistor de 1 Ω, de a hacia b
    return {
        'I [A]': I_R,
        'i(t) [A]': senoide((I_R, w)),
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
