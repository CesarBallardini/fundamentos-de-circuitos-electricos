"""Problema 4.28 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de corriente controlada por Vo.

Figura 4.96: 8 V (+ en p); 1 Ω de p a a; 4 Ω de a a b (Io, Vo); 3 Ω de b a tierra y, en paralelo, la fuente
dependiente Vo/3 de b a tierra. Vo/3 ∥ 3 Ω pasa a una fuente de tensión 3·Vo/3 = Vo en serie con 3 Ω, que se opone
a su caída: vb = 3Io − Vo. Con Vo = 4Io, la LTK del lazo da 8 = (1 + 4 + 3)Io − 4Io.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    io = 8.0 / (1.0 + 4.0 + 3.0 - 4.0)
    return {'Io [A]': io}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
