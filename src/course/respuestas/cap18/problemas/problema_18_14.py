"""Problema 18.14 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): cinco señales con exponenciales y senoides.

Cinco señales: exponenciales con senoides, un ciclo de seno, una corrida a t < 0 y una con sgn e impulso.

a) e^(−t)cos(3t + π)u(t); b) sen πt entre −1 y 1; c) e^(−2t)cos πt u(t − 1); d) e^(−2t)sen 4t u(−t);
e) 4 sgn(t − 2) + 3δ(t) − 2u(t − 2).

Planteo: a) cos(3t + π) = −cos 3t; b) señal impar, −2j ∫ sen πt sen ωt dt entre 0 y 1; c) e^(−2t)cos πt =
−e^(−2)e^(−2(t − 1))cos π(t − 1) y corrimiento de 1 s; d) se cambia t por −t; e) sgn ⇔ 2/jω, u ⇔ πδ(ω) + 1/jω, δ ⇔
1 y corrimiento de 2 s. Nota: d) La señal impresa, e^(−2t) sen 4t u(−t), crece sin límite cuando t → −∞ y no tiene
transformada de Fourier; se resolvió e^(2t) sen 4t u(−t), que decae. e) Transformada en el sentido de límite;
e^(−j2ω)δ(ω) = δ(ω).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': r'$-\dfrac{1 + j\omega}{(1 + j\omega)^{2} + 9}$',
        'b) G(ω)': r'$\dfrac{2\pi j\operatorname{sen}\omega}{\omega^{2} - \pi^{2}}$',
        'c) H(ω)': r'$-\dfrac{e^{-2}e^{-j\omega}(2 + j\omega)}{(2 + j\omega)^{2} + \pi^{2}}$',
        'd) P(ω)': r'$-\dfrac{4}{(2 - j\omega)^{2} + 16}$ (con $e^{2t}$)',
        'e) Q(ω)': r'$3 + \dfrac{6e^{-j2\omega}}{j\omega} - 2\pi\delta(\omega)$',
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
