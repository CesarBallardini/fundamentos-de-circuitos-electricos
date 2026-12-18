"""Problema 10.47 (Alexander y Sadiku, 3.ª ed., sección 10.4): tres fuentes con una de cd entre dos nodos.

Figura 10.92: fuente de 10 sen(t − 30°) V con 1 Ω y 1/6 F en serie hasta el nodo A; de A a tierra 2 Ω; una fuente
de 24 V de continua de A a B, con el + en B; una fuente de 2 cos 3t A que entra en B; de B a C un inductor de
2 H, y de C a tierra 4 Ω (corriente io, hacia abajo).

Continua: el capacitor queda abierto e io = 24/(2 + 4) = 4 A. En alterna la fuente de 24 V es un corto que une
A y B. Con ω = 1 rad/s (10∠−120° V): (V1 − VA)/(1 − j6) = VA/2 + VA/(4 + j2), io = VA/(4 + j2). Con
ω = 3 rad/s (2∠0° A): VA = 2/[1/(1 − j2) + 1/2 + 1/(4 + j6)], io = VA/(4 + j6).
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
    io_cc = 24 / (2 + 4)  # continua: el capacitor abierto
    V1 = cmath.rect(10, math.radians(-120))  # 10 sen(t − 30°) = 10 cos(t − 120°)
    Zs1, Zc1 = 1 + 1 / (1j * 1 / 6), 4 + 1j * 1 * 2  # ω = 1: 1 − j6 Ω y 4 + j2 Ω
    VA1 = (V1 / Zs1) / (1 / Zs1 + 1 / 2 + 1 / Zc1)
    Io1 = VA1 / Zc1
    Zs3, Zc3 = 1 + 1 / (1j * 3 / 6), 4 + 1j * 3 * 2  # ω = 3: 1 − j2 Ω y 4 + j6 Ω
    VA3 = 2 / (1 / Zs3 + 1 / 2 + 1 / Zc3)
    Io3 = VA3 / Zc3
    return {
        'io(t) [A]': senoide((Io1, 1), (Io3, 3), constante=io_cc),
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
