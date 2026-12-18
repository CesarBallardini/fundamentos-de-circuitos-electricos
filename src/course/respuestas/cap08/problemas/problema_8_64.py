"""Problema 8.64 (Alexander y Sadiku, 3.ª ed., sección 8.8): ecuación de un filtro con seguidor.

vs y 2 Ω llegan al nodo x; 1 Ω de x a y, la entrada no inversora de un seguidor de tensión (vo = vy); 1 F de y a la
referencia; 0.5 F de x a la salida vo.

LCK en y: (vx − vo)/1 = 1·dvo/dt. LCK en x: (vs − vx)/2 = (vx − vo)/1 + 0.5·d(vx − vo)/dt. Eliminando vx:
R1R2CxCy·vo'' + (R1 + R2)Cy·vo' + vo = vs.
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


def suma(terminos, tolerancia=1e-9):
    """Suma KaTeX de términos (coeficiente, factor); el coeficiente 1 se omite delante de un factor.

    Se omiten los términos menores que tolerancia·(el mayor); con tolerancia 0, sólo los nulos.
    """
    mayor = max((abs(c) for c, _ in terminos), default=0.0)
    texto = ''
    for coeficiente, factor in terminos:
        if abs(coeficiente) <= tolerancia * mayor or coeficiente == 0:
            continue
        modulo = numero(abs(coeficiente))
        cuerpo = modulo if not factor else ('' if modulo == '1' else modulo) + factor
        if not texto:
            texto = f'-{cuerpo}' if coeficiente < 0 else cuerpo
        else:
            texto += f' {"-" if coeficiente < 0 else "+"} {cuerpo}'
    return texto or '0'


def edo(variable, a1, a0, derecha):
    """Ecuación diferencial d²x/dt² + a1·dx/dt + a0·x = derecha, en KaTeX y entre signos de dólar."""
    terminos = [(1.0, f'\\frac{{d^2{variable}}}{{dt^2}}'), (a1, f'\\frac{{d{variable}}}{{dt}}'), (a0, variable)]
    return f'${suma(terminos, tolerancia=0.0)} = {derecha}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, Cx, Cy = 2.0, 1.0, 0.5, 1.0  # Ω, Ω, F (de x a vo), F (de y a la referencia)
    a2 = R1 * R2 * Cx * Cy  # coeficiente de vo''
    a1, a0 = (R1 + R2) * Cy / a2, 1 / a2
    derecha = 'v_s' if a0 == 1 else f'{numero(a0)}v_s'
    return {'ecuación': edo('v_o', a1, a0, derecha)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
