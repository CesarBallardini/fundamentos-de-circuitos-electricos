"""Problema 19.99 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): equivalencia entre una T y una π.

Figura 19.135: T (Z1, Z2 y Z3 en la rama común) y π (Zb entre los puertos, Zc del lado del puerto 1 y Za del lado del
puerto 2), equivalentes. z de la T: [Z1 + Z3, Z3; Z3, Z2 + Z3]. z de la π, con Σ = Za + Zb + Zc: z11 = Zc(Za + Zb)/Σ,
z12 = z21 = ZaZc/Σ y z22 = Za(Zb + Zc)/Σ. Igualando resultan las ecuaciones (9.67) y (9.68). Las respuestas son las
fórmulas.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Δ → Y (9.68)': (
            '$\\mathbf{Z}_1 = \\frac{\\mathbf{Z}_b\\mathbf{Z}_c}{\\Sigma},\\ \\mathbf{Z}_2 = '
            '\\frac{\\mathbf{Z}_a\\mathbf{Z}_b}{\\Sigma},\\ \\mathbf{Z}_3 = '
            '\\frac{\\mathbf{Z}_c\\mathbf{Z}_a}{\\Sigma},\\ \\Sigma = \\mathbf{Z}_a + \\mathbf{Z}_b + '
            '\\mathbf{Z}_c$'
        ),
        'Y → Δ (9.67)': (
            '$\\mathbf{Z}_a = \\frac{N}{\\mathbf{Z}_1},\\ \\mathbf{Z}_b = \\frac{N}{\\mathbf{Z}_3},\\ '
            '\\mathbf{Z}_c = \\frac{N}{\\mathbf{Z}_2},\\ N = \\mathbf{Z}_1\\mathbf{Z}_2 + '
            '\\mathbf{Z}_2\\mathbf{Z}_3 + \\mathbf{Z}_3\\mathbf{Z}_1$'
        ),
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
