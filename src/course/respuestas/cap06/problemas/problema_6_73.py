"""Problema 6.73 (Alexander y Sadiku, 3.ª ed., sección 6.6): un integrador no inversor.

Figura 6.90: amplificador no inversor de ganancia 2 (R y R) con un capacitor en su entrada +: esa entrada está en
un nodo p con C a la referencia, R desde vi y R desde la salida. vo = 2vp y la LCK en p da
(vi − vp)/R + (vo − vp)/R = C dvp/dt; como vo − vp = vp, queda vi/R = C dvp/dt, y vo = (2/RC)∫vi dt. La
respuesta es una fórmula.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # vo = 2·vp y C dvp/dt = vi/R: vo = (2/RC)∫₀ᵗ vi dt.
    return {'vo(t)': '$v_o=\\dfrac{2}{RC}\\displaystyle\\int_0^t v_i\\,dt$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
