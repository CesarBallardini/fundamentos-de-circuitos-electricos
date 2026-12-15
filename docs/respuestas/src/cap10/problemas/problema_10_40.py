"""Problema 10.40 (Alexander y Sadiku, 3.ª ed., sección 10.4): superposición de una fuente de ca y una de cd.

Figura 10.85: fuente de 10 cos 4t V con 4 Ω en serie hasta el nodo A; de A a tierra un inductor de 1 H (corriente
io, hacia abajo); de A a B 2 Ω, y en B una fuente de 8 V de continua.

Continua: el inductor es un corto, A queda a tierra e io = 8/2 = 4 A. Alterna (ω = 4 rad/s, la fuente de 8 V en
corto): LCK en A, (10 − VA)/4 = VA/(j4) + VA/2, e io = VA/(j4). Las dos respuestas se suman en el tiempo; no
hay .cir porque la respuesta es una función del tiempo con dos frecuencias (0 y 4 rad/s).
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
    io_cc = 8 / 2  # continua: el inductor es un corto
    w = 4.0  # rad/s
    ZL = 1j * w * 1  # j4 Ω
    VA = (10 / 4) / (1 / 4 + 1 / ZL + 1 / 2)  # alterna, con la fuente de 8 V en corto
    Io = VA / ZL
    return {
        'io(t) [A]': senoide((Io, w), constante=io_cc),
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
