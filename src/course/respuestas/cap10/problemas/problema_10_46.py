"""Problema 10.46 (Alexander y Sadiku, 3.ª ed., sección 10.4): tres fuentes: dos de ca y una de cd.

Figura 10.91: fuente de 12 cos 3t V con 6 Ω en serie hasta el nodo A; de A a tierra un capacitor de 1/12 F (tensión
vo) y una fuente de 4 sen 2t A que entra en A; de A al nodo B un inductor de 2 H, y en B una fuente de 10 V de
continua.

Continua: el inductor es un corto, vo = 10 V. Con ω = 3 rad/s (−j4 Ω, j6 Ω, las otras fuentes anuladas): LCK
en A, (12 − VA)/6 = VA/(−j4) + VA/(j6). Con ω = 2 rad/s: 4∠−90° A sobre 6 Ω ∥ −j6 Ω ∥ j4 Ω.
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
    vo_cc = 10.0  # continua: el inductor une A con la fuente de 10 V
    ZC3, ZL3 = 1 / (1j * 3 / 12), 1j * 3 * 2  # −j4 Ω y j6 Ω
    Vo3 = (12 / 6) / (1 / 6 + 1 / ZC3 + 1 / ZL3)  # sólo la fuente de 12 cos 3t V
    ZC2, ZL2 = 1 / (1j * 2 / 12), 1j * 2 * 2  # −j6 Ω y j4 Ω
    Vo2 = -4j / (1 / 6 + 1 / ZC2 + 1 / ZL2)  # sólo la de 4 sen 2t A = 4∠−90° A
    return {
        'vo(t) [V]': senoide((Vo3, 3), (Vo2, 2), constante=vo_cc),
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
