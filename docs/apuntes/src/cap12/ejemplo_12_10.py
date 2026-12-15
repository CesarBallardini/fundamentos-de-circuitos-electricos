"""Ejemplo 12.10 (Alexander y Sadiku, 3.ª ed., sección 12.8, pp. 527–528): estrella desbalanceada de tres conductores.

Figura 12.25: fuente en estrella de 120 V rms en secuencia abc, carga en estrella sin neutro con j5 Ω en A,
10 Ω en B y −j10 Ω en C. El libro usa dos mallas; aquí, Millman da la tensión del neutro de la carga,
VNn = Σ(V/Z)/Σ(1/Z), e Ia = (Van − VNn)/ZA, etc. La carga absorbe Σ|I|²Z; las fuentes, −Σ V·I* (la potencia que
entregan, con signo menos, como la escribe el libro).

Respuesta del libro: Ia = 56.78∠0°, Ib = 25.46∠135°, Ic = 42.75∠−155.1° A; SL = 6480 − j2156 VA; Ss = −6480 + j2156 VA.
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


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    v = terna(fasor(120, 0))
    z = (5j, 10, -10j)
    vnn = millman(v, z)
    ia, ib, ic = ((vf - vnn) / zf for vf, zf in zip(v, z, strict=True))
    corrientes = (ia, ib, ic)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'S carga [VA]': sum(abs(i) ** 2 * zf for i, zf in zip(corrientes, z, strict=True)),
        'S fuente [VA]': -sum(vf * i.conjugate() for vf, i in zip(v, corrientes, strict=True)),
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
