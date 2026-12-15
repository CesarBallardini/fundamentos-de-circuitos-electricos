"""Problema 12.53 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella sin neutro con j100, 60 y 80 Ω.

Estrella de 240 V rms (abc) sin neutro, con j100 Ω en la fase a, 60 Ω en la b y 80 Ω en la c. Millman da la
tensión del neutro de la carga, VNn = Σ(V/Z)/Σ(1/Z); Ia = (Van − VNn)/ZA, etc.; S = Σ|I|²·Z y sólo las
resistencias absorben potencia activa. La rama a está dibujada como bobina y rotulada 100 Ω sin j: se resuelve
también con un resistor de 100 Ω.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def terna(va, secuencia='abc'):
    """Las tres tensiones (o corrientes) balanceadas que empiezan en va: (Va, Vb, Vc)."""
    giro = -120.0 if secuencia == 'abc' else 120.0
    return va, va * fasor(1, giro), va * fasor(1, -giro)


def millman(tensiones, impedancias):
    """Tensión VNn del neutro de una estrella sin neutro: Σ(V/Z)/Σ(1/Z), con V las fuentes respecto de n."""
    return sum(v / z for v, z in zip(tensiones, impedancias, strict=True)) / sum(1 / z for z in impedancias)


def estrella_flotante(impedancias):
    """Corrientes de línea, potencia compleja y VNn de la estrella sin neutro con esas impedancias."""
    v = terna(fasor(240, 0))
    vnn = millman(v, impedancias)
    corrientes = tuple((vf - vnn) / zf for vf, zf in zip(v, impedancias, strict=True))
    s = sum(abs(i) ** 2 * zf for i, zf in zip(corrientes, impedancias, strict=True))
    return corrientes, s, vnn


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    (ia, ib, ic), s, vnn = estrella_flotante((100j, 60.0, 80.0))
    (ra, rb, rc), sr, _ = estrella_flotante((100.0, 60.0, 80.0))
    otra = 'con 100 Ω resistivo: '
    return {
        'a) Ia [A]': ia,
        'a) Ib [A]': ib,
        'a) Ic [A]': ic,
        'b) P [W]': s.real,
        'b) S [VA]': s,
        'VNn [V]': vnn,
        otra + 'a) Ia [A]': ra,
        otra + 'a) Ib [A]': rb,
        otra + 'a) Ic [A]': rc,
        otra + 'b) P [W]': sr.real,
    }


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
