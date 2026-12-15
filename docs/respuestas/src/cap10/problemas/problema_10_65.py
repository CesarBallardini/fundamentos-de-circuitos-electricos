"""Problema 10.65 (Alexander y Sadiku, 3.ª ed., sección 10.6): Norton visto por un inductor.

Figura 10.108: con ω = 2 rad/s: un capacitor de 1/4 F a tierra y 2 Ω hasta el nodo M; de M a tierra un inductor de
4 H (corriente io); de M al nodo TR una fuente de 5 cos 2t V con el + en M, y de TR a tierra un capacitor de
1/2 F.

Impedancias −j2, j8 y −j1 Ω. Norton visto por el inductor: ZN = (2 − j2) ∥ (−j1). Con M en corto a tierra,
VTR = −5 V; la corriente del capacitor de 1/2 F, VTR/(−j1), es la que pasa por la fuente de M hacia TR, y la
del corto es la opuesta: IN = −VTR/(−j1). Luego io = IN·ZN/(ZN + j8).
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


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
    ZC1 = 1 / (1j * w * 0.25)  # −j2 Ω
    ZC2 = 1 / (1j * w * 0.5)  # −j1 Ω
    ZL = 1j * w * 4  # j8 Ω
    ZN = par(2 + ZC1, ZC2)
    V_TR = 0 - 5  # M en corto: VM − VTR = 5
    IN = -V_TR / ZC2
    Io = IN * ZN / (ZN + ZL)
    return {
        'ZN [Ω]': ZN,
        'IN [A]': IN,
        'io(t) [A]': senoide((Io, w)),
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
