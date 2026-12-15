"""Problema 18.32 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): cuatro transformadas inversas.

a) e^(jω)/(1 − jω); b) 2e^(−|ω|); c) 1/(1 + ω²)²; d) δ(ω)/(1 + j2ω).

Planteo: a) e^(t)u(−t) ⇔ 1/(1 − jω) y adelanto de 1 s; b) dualidad con e^(−|t|) ⇔ 2/(1 + ω²); c) convolución de
e^(−|t|)/2 consigo misma; d) δ(ω)G(ω) = G(0)δ(ω). Nota: b) El enunciado imprime 2e^(|ω|), que crece sin límite y no
tiene inversa; se resolvió el 2e^(−|ω|), que decae y es lo que se quiso escribir.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f1(t)': '$e^{t + 1}u(-t - 1)$',
        'b) f2(t)': r'$\dfrac{2}{\pi(1 + t^{2})}$',
        'c) f3(t)': r'$\tfrac{1}{4}(1 + \lvert t\rvert)e^{-\lvert t\rvert}$',
        'd) f4(t)': r'$\dfrac{1}{2\pi}$',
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
