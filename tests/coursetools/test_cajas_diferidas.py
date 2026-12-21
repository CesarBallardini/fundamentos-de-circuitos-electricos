"""Pruebas del hook que saca el contenido de las cajas «Código del …» y «Desarrollo del …» a archivos propios."""

from typing import cast

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import File, Files
from mkdocs.structure.pages import Page

from coursetools.hooks.cajas_diferidas import diferir, nombre_de_archivo, on_page_content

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
    assert nombre_de_archivo('problema de práctica 3.1') == 'problema-de-practica-3-1'
    assert nombre_de_archivo('ejemplo propio 2.3') == 'ejemplo-propio-2-3'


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


def test_el_desarrollo_de_un_problema_tambien_se_difiere():
    cuerpo = '<p><em>Planteo.</em> <span class="arithmatex">\\(v = iR\\)</span></p>\n'
    pagina = '\n'.join(
        [
            f'<details class="note">\n<summary>Desarrollo del problema 3.1</summary>\n{cuerpo}</details>',
            caja('Código del problema 3.1'),
        ]
    )
    html, archivos = diferir(pagina)
    assert list(archivos) == ['desarrollo-problema-3-1.html', 'problema-3-1.html']
    assert '<a href="cajas/desarrollo-problema-3-1.html">Ver el desarrollo</a>' in html
    assert '<a href="cajas/problema-3-1.html">Ver el código</a>' in html
    assert 'arithmatex' not in html
    assert archivos['desarrollo-problema-3-1.html'].endswith(cuerpo)
    assert '<title>Desarrollo del problema 3.1</title>' in archivos['desarrollo-problema-3-1.html']


def test_otras_cajas_y_admoniciones_no_cambian():
    pagina = '\n'.join(
        [
            caja('Solución'),
            '<details class="note">\n<summary>Código del ejemplo 1.1</summary>\n<p>x</p>\n</details>',
            '<details class="example">\n<summary>Desarrollo del problema 1.1</summary>\n<p>x</p>\n</details>',
            '<details class="note">\n<summary>Desarrollos varios</summary>\n<p>x</p>\n</details>',
            '<div class="admonition warning"><p class="admonition-title">Errata del libro</p></div>',
        ]
    )
    assert diferir(pagina) == (pagina, {})


def test_el_hook_escribe_las_cajas_junto_a_la_pagina(tmp_path):
    archivo = File('respuestas/cap08.md', str(tmp_path / 'docs'), str(tmp_path / 'site'), use_directory_urls=True)
    # Config.__new__ de mkdocs está anotado como «-> Config», así que pyright no ve que MkDocsConfig() da una
    # MkDocsConfig.
    config = cast('MkDocsConfig', MkDocsConfig())
    pagina = Page(None, archivo, config)
    html = on_page_content(f'<p>A.</p>\n{caja("Código del problema 8.1")}', pagina, config, Files([archivo]))
    assert 'href="cajas/problema-8-1.html"' in html
    assert 'tabbed-set' not in html
    escrito = tmp_path / 'site' / 'respuestas' / 'cap08' / 'cajas' / 'problema-8-1.html'
    assert escrito.read_bytes() == diferir(caja('Código del problema 8.1'))[1]['problema-8-1.html'].encode()
    # Una página sin cajas no crea la carpeta.
    otro = File('apuntes/cap01.md', str(tmp_path / 'docs'), str(tmp_path / 'site'), use_directory_urls=True)
    assert on_page_content('<p>Sin cajas.</p>', Page(None, otro, config), config, Files([otro])) == '<p>Sin cajas.</p>'
    assert not (tmp_path / 'site' / 'apuntes').exists()
