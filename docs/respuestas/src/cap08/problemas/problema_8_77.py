"""Problema 8.77 (Alexander y Sadiku, 3.ª ed., sección 8.10): dual de un circuito con 1 F, 0.25 H y 1 Ω en paralelo.

1 F, 0.25 H y 1 Ω en paralelo; 5 A en paralelo con 2 Ω; 3 Ω y 12 V cierran el circuito.
Mallas: 1 entre 1 F y 0.25 H, 2 entre 0.25 H y 1 Ω, 3 la central (1, 2 y 3 Ω, 12 V) y 4 entre 5 A y 2 Ω.

Cada elemento del original se da por las dos mallas que separa, (tipo, valor, malla a, malla b), con las corrientes
de malla en sentido horario y la malla 0 como el exterior. Una fuente de tensión va con la malla que la recorre de
− a + primero; una fuente de corriente, con la malla cuyo sentido coincide con la flecha (valor negativo si va
contra el sentido horario). El dual tiene un nodo por malla, la referencia por el exterior, y cada elemento por su
dual: R → 1/R, L → C y C → L con el mismo número, fuente de tensión → fuente de corriente y al revés.
"""

import sys


def numero(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def dual(mallas):
    """El circuito dual: un nodo por malla (el exterior es la referencia 0) y cada elemento por su dual.

    Cada elemento de la malla es (tipo, valor, malla a, malla b). R → 1/R, L → C y C → L con el mismo número; una
    fuente de tensión que sube en la malla a pasa a ser una fuente de corriente que entra en el nodo a
    ('I', valor, desde, hacia); una fuente de corriente en el sentido de la malla a, una fuente de tensión con + en
    el nodo a ('V', valor, mas, menos).
    """
    pares = {'R': 'R', 'L': 'C', 'C': 'L', 'V': 'I', 'I': 'V'}
    resultado = []
    for clase, valor, a, b in mallas:
        if clase == 'R':
            resultado.append(('R', 1.0 / valor, a, b))
        elif clase == 'V':
            resultado.append(('I', valor, b, a))
        else:
            resultado.append((pares[clase], valor, a, b))
    return resultado


def describir(elementos):
    """Texto con los elementos de un circuito dado por nodos."""
    unidades = {'R': 'Ω', 'L': 'H', 'C': 'F', 'V': 'V', 'I': 'A'}
    partes = []
    for clase, valor, a, b in elementos:
        cantidad = f'{numero(valor).replace("-", "−")} {unidades[clase]}'
        if clase == 'I':
            partes.append(f'{cantidad} del nodo {a} al {b}')
        elif clase == 'V':
            partes.append(f'{cantidad} con + en {a} y − en {b}')
        else:
            partes.append(f'{cantidad} entre {a} y {b}')
    return ', '.join(partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    mallas = [
        ('C', 1.0, '1', '0'),
        ('L', 0.25, '1', '2'),
        ('R', 1.0, '2', '3'),
        ('R', 2.0, '3', '4'),
        ('R', 3.0, '3', '0'),
        ('V', 12.0, '0', '3'),
        ('I', 5.0, '4', '0'),
    ]
    return {'dual': describir(dual(mallas))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
