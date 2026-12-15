"""Problema 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.2): nodo con una fuente de tensión y una de corriente.

Figura 10.52: con ω = 4 rad/s: la fuente de 16 sen 4t V con un resistor de 4 Ω y un capacitor de 1/12 F en serie
llega al nodo A; de A a tierra bajan un resistor de 1 Ω (con la tensión vo), una fuente de 2 cos 4t A que
entra en A y una rama de 2 H en serie con 6 Ω.

Fasores: 16 sen 4t = 16 cos(4t − 90°) es −j16 V; 1/12 F es −j3 Ω y 2 H es j8 Ω. LCK en A:
(Vs − Vo)/(4 − j3) + 2 = Vo/1 + Vo/(6 + j8).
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
    w = 4.0  # rad/s
    Vs = -16j  # 16 sen 4t = 16 cos(4t − 90°)
    Z1 = 4 + 1 / (1j * w / 12)  # 4 Ω y 1/12 F en serie: 4 − j3 Ω
    Z2 = 6 + 1j * w * 2  # 6 Ω y 2 H en serie: 6 + j8 Ω
    Vo = (Vs / Z1 + 2) / (1 / Z1 + 1 / 1 + 1 / Z2)
    return {
        'Vo [V]': Vo,
        'vo(t) [V]': senoide((Vo, w)),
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
