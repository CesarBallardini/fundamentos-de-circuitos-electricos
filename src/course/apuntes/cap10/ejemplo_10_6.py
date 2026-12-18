"""Ejemplo 10.6 (Alexander y Sadiku, 3.ª ed., sección 10.4, pp. 422–424): superposición con tres frecuencias.

Circuito de la figura 10.13: fuente de 10 cos 2t V a la izquierda; de su borne superior, un inductor de
2 H hasta el nodo A, al que entra una fuente de 2 sen 5t A; de A a B un resistor de 1 Ω, con vo = vA − vB; de B a
tierra un capacitor de 0.1 F; de B, un resistor de 4 Ω hasta el + de una fuente de cd de 5 V.

Superposición con una fuente por vez: la de cd (inductor en corto, capacitor abierto) da v1; la de 10 cos 2t V
(ω = 2 rad/s), V2; la de 2 sen 5t A = 2∠−90° A (ω = 5 rad/s), V3. Los fasores de frecuencias distintas no se suman:
vo(t) = v1 + |V2| cos(2t + ∠V2) + |V3| cos(5t + ∠V3).

Respuesta del libro: vo = −1 + 2.498 cos(2t − 30.79°) + 2.33 sen(5t + 10°) V (errata: V3 = 2.328∠−77.91° V,
es decir 2.328 sen(5t + 12.09°) V).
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
    """Las magnitudes pedidas, con la unidad en la clave."""
    # Fuente de cd (ω = 0): el inductor es un corto y el capacitor un abierto.
    v1 = -5 / (4 + 1) * 1  # 1 A de B hacia A por el resistor de 1 Ω
    # Fuente de 10 cos 2t V: la de corriente abierta y la de 5 V en corto.
    w2 = 2.0  # rad/s
    ZB = par(1 / (1j * w2 * 0.1), 4)  # el capacitor en paralelo con 4 Ω
    V2 = 10 / (1j * w2 * 2 + 1 + ZB) * 1  # la corriente del lazo por el resistor de 1 Ω
    # Fuente de 2 sen 5t A = 2∠−90° A: la de 10 V y la de 5 V en corto.
    w3 = 5.0  # rad/s
    Z1 = par(1 / (1j * w3 * 0.1), 4)
    VA = -2j * par(1j * w3 * 2, 1 + Z1)
    V3 = VA / (1 + Z1) * 1  # divisor de tensión sobre el resistor de 1 Ω
    return {
        'v1 [V]': v1,
        'V2 [V]': V2,
        'V3 [V]': V3,
        'vo(t) [V]': senoide((V2, w2), (V3, w3), constante=v1),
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
