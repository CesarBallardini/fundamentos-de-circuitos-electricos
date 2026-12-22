"""Ejemplo propio 2.5 (apuntes del capítulo 2, sección 2.6): una red en escalera.

Una fuente de 30 V entre el nodo 1 (+) y tierra; R1 = 4 Ω de 1 a a, R2 = 12 Ω de a a tierra, R3 = 2 Ω de a a b y
R4 = 4 Ω de b a tierra. Se reduce desde el extremo lejano (R3 + R4, en paralelo con R2, en serie con R1) y se vuelve
con divisores de tensión y de corriente.

Resultado de los apuntes: Req = 8 Ω, i = 3.75 A, va = 15 V, vb = 10 V, iR2 = 1.25 A, iR3 = 2.5 A.
"""

import sys


def paralelo(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1 / sum(1 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vs, r1, r2, r3, r4 = 30.0, 4.0, 12.0, 2.0, 4.0
    r_a = paralelo(r2, r3 + r4)  # lo que hay del nodo a a tierra
    req = r1 + r_a
    i = vs / req
    va = vs * r_a / req  # divisor de tensión
    return {
        'Req [Ω]': req,
        'i [A]': i,
        'va [V]': va,
        'vb [V]': va * r4 / (r3 + r4),
        'iR2 [A]': i * (r3 + r4) / (r2 + r3 + r4),  # divisor de corriente
        'iR3 [A]': i * r2 / (r2 + r3 + r4),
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
