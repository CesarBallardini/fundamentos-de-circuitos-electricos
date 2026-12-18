"""Problema 18.15 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): impulsos y sus derivadas.

a) δ(t + 3) − δ(t − 3); b) la integral de 2δ(t − 1) en todo el eje; c) δ(3t) − δ′(2t).

Planteo: δ(t − t0) ⇔ e^(−jωt0); b) la integral vale 2 para todo t y 1 ⇔ 2πδ(ω); c) δ(at) = δ(t)/|a| y, derivando,
δ′(2t) = δ′(t)/4, con δ′ ⇔ jω. Nota: b) Como está impresa, la integral es definida y da la constante 2. Si se quiso
escribir el límite superior t, la señal sería 2u(t − 1), con transformada 2πδ(ω) + 2e^(−jω)/jω.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': r'$e^{j3\omega} - e^{-j3\omega} = 2j\operatorname{sen} 3\omega$',
        'b) F(ω)': r'$4\pi\delta(\omega)$',
        'c) F(ω)': r'$\dfrac{1}{3} - \dfrac{j\omega}{4}$',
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
