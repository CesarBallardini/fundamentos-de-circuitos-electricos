"""Problema 14.93 (Alexander y Sadiku, 3.ª ed., sección 14.12): puente desfasador RC.

Dos ramas entre la fuente y tierra: R arriba y C abajo (punto medio x) y C arriba y R abajo (punto medio y); Vo
entre x e y. V(x) = Vs/(1 + sRC) y V(y) = Vs·sRC/(1 + sRC), así que H = (1 − sRC)/(1 + sRC), que se escribe como
texto. En s = jω, numerador y denominador son conjugados: |H| = 1 a toda frecuencia (aquí, con ωRC = 1) y la fase
es −2·arctan(ωRC).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    x = 1.0  # ωRC; el módulo es 1 para cualquier valor
    return {'H(s)': r'$\frac{1 - sRC}{1 + sRC}$', '|H|': abs((1 - 1j * x) / (1 + 1j * x))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
