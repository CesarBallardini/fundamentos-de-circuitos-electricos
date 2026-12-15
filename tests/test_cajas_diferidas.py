"""Pruebas del hook que saca el contenido de las cajas «Código del …» a archivos propios (tools/)."""

from cajas_diferidas_hook import diferir, nombre_de_archivo

CUERPO = (
    '<div class="tabbed-set tabbed-alternate" data-tabs="3:2"><input checked="checked" id="__tabbed_3_1" '
    'name="__tabbed_3" type="radio" /></div>\n<div class="highlight"><span class="filename">ejemplo_13_3.py</span>'
    '<pre><span></span><code>print(1 &lt; 2)\n</code></pre></div>\n'
)


def caja(titulo, cuerpo=CUERPO):
    return f'<details class="example">\n<summary>{titulo}</summary>\n{cuerpo}</details>'


def test_nombre_de_archivo():
    assert nombre_de_archivo('ejemplo 13.3') == 'ejemplo-13-3'
    assert nombre_de_archivo('problema B.4') == 'problema-b-4'


def test_la_caja_queda_con_un_enlace_y_su_contenido_va_al_archivo():
    pagina = f'<p>Antes.</p>\n{caja("Código del ejemplo 13.3")}\n<p>Después.</p>'
    html, archivos = diferir(pagina)
    assert html == (
        '<p>Antes.</p>\n<details class="example">\n<summary>Código del ejemplo 13.3</summary>\n'
        '<p class="caja-diferida"><a href="cajas/ejemplo-13-3.html">Ver el código</a></p>\n</details>\n'
        '<p>Después.</p>'
    )
    assert list(archivos) == ['ejemplo-13-3.html']
    texto = archivos['ejemplo-13-3.html']
    assert texto.startswith('<!DOCTYPE html>\n<meta charset="utf-8">\n<title>Código del ejemplo 13.3</title>\n')
    assert texto.endswith(CUERPO.strip() + '\n')


def test_cada_caja_tiene_su_archivo_y_un_nombre_repetido_lleva_numero():
    pagina = '\n'.join(
        [caja('Código del problema 8.1'), caja('Código del problema 8.2'), caja('Código del problema 8.1')]
    )
    html, archivos = diferir(pagina)
    assert list(archivos) == ['problema-8-1.html', 'problema-8-2.html', 'problema-8-1-2.html']
    assert html.count('class="caja-diferida"') == 3
    assert 'tabbed-set' not in html


def test_otras_cajas_y_admoniciones_no_cambian():
    pagina = '\n'.join(
        [
            caja('Solución'),
            '<details class="note">\n<summary>Código del ejemplo 1.1</summary>\n<p>x</p>\n</details>',
            '<div class="admonition warning"><p class="admonition-title">Errata del libro</p></div>',
        ]
    )
    assert diferir(pagina) == (pagina, {})
