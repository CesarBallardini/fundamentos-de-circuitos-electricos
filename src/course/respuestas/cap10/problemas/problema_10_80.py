"""Problema 10.80 (Alexander y Sadiku, 3.ª ed., sección 10.7): dos amplificadores con realimentación global.

Figura 10.123: vs = 4 cos(1000t − 60°) V entra por 0.1 µF a la entrada − del primer amplificador, que tiene 20 kΩ de
realimentación; el segundo integra con 10 kΩ en la entrada y 0.2 µF en la realimentación, y 50 kΩ llevan su
salida de vuelta a la entrada − del primero.

Entrada − del segundo: Vo1/10k + jωC2·Vo = 0, es decir Vo1 = −j2Vo; entrada − del primero:
jωC1·Vs + Vo1/20k + Vo/50k = 0.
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
    w = 1e3  # rad/s
    Vs = cmath.rect(4, math.radians(-60))
    YC1, YC2 = 1j * w * 0.1e-6, 1j * w * 0.2e-6
    k = -10e3 * YC2  # Vo1 = k·Vo (entrada − del segundo)
    Vo = -YC1 * Vs / (k / 20e3 + 1 / 50e3)  # entrada − del primero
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
