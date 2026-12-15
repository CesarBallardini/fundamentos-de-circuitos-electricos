"""Problema 4.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): corriente con valores literales.

Figura 4.149: vs (+ en p); Rs de p a m (ix); Ro de m a tierra; la fuente dependiente βix entra a m. βix ∥ Ro
pasa a una fuente de tensión βixRo en serie con Ro (con el + en m), y la LTK del único lazo da
vs = Rs·ix + Ro·ix + βRo·ix. El enunciado no da valores: la respuesta es una fórmula, en LaTeX como en la página de
respuestas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'ix': '$\\dfrac{v_s}{R_s + (1+\\beta)R_o}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
