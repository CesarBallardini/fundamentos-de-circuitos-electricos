"""Problema 10.45 (Alexander y Sadiku, 3.ª ed., sección 10.4): un lazo con dos fuentes de frecuencias distintas.

Figura 10.90: un solo lazo: la fuente de 16 cos(10t + 30°) V, un resistor de 20 Ω (corriente i), una fuente de
6 sen 4t V con el + del lado del resistor y un inductor de 300 mH.

Para cada pulsación, con la otra fuente en corto: I = (V1 − V2)/(20 + jωL), es decir 16∠30°/(20 + j3) a
10 rad/s y −6∠−90°/(20 + j1.2) a 4 rad/s; las dos respuestas se suman en el tiempo. La etiqueta «−j1 Ω» que
la figura muestra junto a la fuente de la derecha no tiene elemento dibujado y se ignora.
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
    V1 = cmath.rect(16, math.radians(30))
    V2 = -6j  # 6 sen 4t = 6 cos(4t − 90°)
    I10 = V1 / (20 + 1j * 10 * 0.3)  # sólo V1, ω = 10 rad/s
    I4 = -V2 / (20 + 1j * 4 * 0.3)  # sólo V2, ω = 4 rad/s
    return {
        'i(t) [A]': senoide((I10, 10), (I4, 4)),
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
