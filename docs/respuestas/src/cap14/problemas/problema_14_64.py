"""Problema 14.64 (Alexander y Sadiku, 3.ª ed., sección 14.8): inversor con dos redes RC.

Inversor con Ri en serie con Ci a la entrada y Rf en paralelo con Cf en la realimentación: H = −Zf/Zi con
Zi = Ri + 1/sCi = (1 + sRiCi)/sCi y Zf = Rf/(1 + sRfCf), así que H = −sRfCi/((1 + sRfCf)(1 + sRiCi)).
H(0) = H(∞) = 0: un pasabanda. Las respuestas se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'H(s)': r'$-\frac{sR_fC_i}{(1 + sR_fC_f)(1 + sR_iC_i)}$', 'tipo': 'pasabanda'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
