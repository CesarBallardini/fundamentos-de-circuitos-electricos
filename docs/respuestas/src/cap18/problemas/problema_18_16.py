"""Problema 18.16 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): transformadas por dualidad.

a) f = 4/t²; b) g = 8/(4 + t²).

Planteo: Dualidad: e^(−a|t|) ⇔ 2a/(a² + ω²) da 2a/(a² + t²) ⇔ 2πe^(−a|ω|), con a = 2; y |t| ⇔ −2/ω² da 1/t² ⇔ −π|ω|
(también: 1/t² = −d(1/t)/dt y 1/t ⇔ −jπ sgn ω). Nota: a) 4/t² no es integrable en el origen: la transformada existe
sólo como función generalizada (la parte finita de Hadamard de la integral, ∫ 4(cos ωt − 1)/t² dt).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': r'$-4\pi\lvert\omega\rvert$',
        'b) G(ω)': r'$4\pi e^{-2\lvert\omega\rvert}$',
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
