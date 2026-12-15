"""Problema 18.27 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas por fracciones parciales en jω.

a) 100/(jω(jω + 10)); b) 10jω/((−jω + 2)(jω + 3)); c) 60/(−ω² + j40ω + 1300); d) δ(ω)/((jω + 1)(jω + 2)).

Planteo: Fracciones parciales en jω: a) 10/jω − 10/(jω + 10), con 1/jω ⇔ ½ sgn(t); b) 4/(2 − jω) − 6/(jω + 3); c)
polos −20 ± j30, 60/((jω + 20)² + 900); d) δ(ω)G(ω) = G(0)δ(ω) y δ(ω) ⇔ 1/2π. Nota: a) Sin impulso en ω = 0, la
señal tiene valor medio nulo: 5 sgn(t), no 10u(t). Si se quiere la respuesta causal de un sistema que parte del
reposo, hay que sumar 10πδ(ω) y queda 10(1 − e^(−10t))u(t).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(t)': r'$5\operatorname{sgn}(t) - 10e^{-10t}u(t)$',
        'b) g(t)': '$4e^{2t}u(-t) - 6e^{-3t}u(t)$',
        'c) h(t)': r'$2e^{-20t}\operatorname{sen}(30t)\,u(t)$',
        'd) y(t)': r'$\dfrac{1}{4\pi}$',
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
