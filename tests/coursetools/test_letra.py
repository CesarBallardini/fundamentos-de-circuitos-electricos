"""La letra de las gráficas y los esquemas propios en los mazos: 16 px o más en el portátil (coursetools.medir_letra).

Corre cada módulo de src/coursetools/figures en una carpeta temporal (unos 35 s en total) y usa las cajas medidas en
tests/coursetools/data/cajas_mazos.json. Necesita matplotlib y schemdraw, del grupo graficas:
uv run --frozen --group graficas pytest tests/coursetools/test_letra.py -q
"""

import textwrap

import pytest

pytest.importorskip('schemdraw')

import matplotlib as mpl

from coursetools.medir_letra import (
    MINIMO_PX,
    Caja,
    Medida,
    Uso,
    cargar_cajas,
    letra_px,
    medir_modulo,
    modulos,
    proporcion_cambiada,
    referencias,
    referencias_medidas,
    revisar_modulo,
)

VOLVER_A_MEDIR = 'Después de cambiar un mazo o el tamaño de una imagen: make slides letra-cajas.'


def caja(w: float = 750, h: float = 400, nw: int = 1500, nh: int = 750, fit: str = 'contain') -> Caja:
    return Caja(
        mazo='cap99-prueba.html',
        diapositiva=3,
        src='img/cap99/grafica-a.png',
        w=w,
        h=h,
        nw=nw,
        nh=nh,
        fit=fit,
        titulo='',
    )


def medida(min_pt: float = 12, ppp: float = 150, ancho_px: int = 1500, alto_px: int = 750) -> Medida:
    return Medida(ppp=ppp, min_pt=min_pt, texto='$v_o$', ancho_px=ancho_px, alto_px=alto_px)


# --- La regla sobre las imágenes reales ---


def test_las_cajas_medidas_son_las_de_los_mazos():
    citadas = referencias()
    medidas = referencias_medidas(cargar_cajas())
    faltan = sorted((citadas - medidas).elements())
    sobran = sorted((medidas - citadas).elements())
    assert not faltan and not sobran, f'{VOLVER_A_MEDIR}\nsin medir: {faltan}\nya no están: {sobran}'


@pytest.mark.parametrize('modulo', modulos())
def test_letra_legible_en_los_mazos(modulo, tmp_path):
    usos = revisar_modulo(modulo, cargar_cajas(), tmp_path)
    fallas = [str(u) for u in usos if u.problema]
    assert not fallas, f'Letra bajo {MINIMO_PX:g} px en el portátil ({VOLVER_A_MEDIR}):\n' + '\n'.join(fallas)


# --- La aritmética ---


def test_letra_px_con_la_imagen_contenida_en_la_caja():
    # 12 pt a 150 ppp son 25 px de la PNG; la caja la achica a la mitad (el ancho manda: 750/1500 < 400/750).
    assert letra_px(medida(), caja()) == pytest.approx(12.5)


def test_letra_px_con_object_fit_cover_manda_el_lado_que_mas_agranda():
    assert letra_px(medida(), caja(fit='cover')) == pytest.approx(25 * 400 / 750)


def test_letra_px_no_redondea():
    # 15.99 px no llega a 16 aunque redondeado lo parezca.
    m = medida(min_pt=15.99 * 72 / 150 / 0.5)
    uso = Uso(caja(), m, letra_px(m, caja()))
    assert uso.px == pytest.approx(15.99)
    assert '15.99 px' in uso.problema


def test_uso_que_cumple_no_tiene_problema():
    m = medida(min_pt=16 * 72 / 150 / 0.5)
    uso = Uso(caja(), m, letra_px(m, caja()))
    assert uso.problema == ''
    assert str(uso).startswith('OK')


def test_uso_de_una_imagen_que_el_modulo_ya_no_dibuja():
    uso = Uso(caja(), None, None)
    assert uso.problema == 'el módulo no la dibuja'
    assert str(uso).startswith('BAJO')


@pytest.mark.parametrize(('alto_px', 'cambiada'), [(750, False), (765, False), (780, True)])
def test_proporcion_cambiada_con_tolerancia_de_tres_por_ciento(alto_px, cambiada):
    assert proporcion_cambiada(medida(alto_px=alto_px), caja()) is cambiada


def test_un_cambio_de_proporcion_pide_volver_a_medir_aunque_la_letra_alcance():
    m = medida(min_pt=40, alto_px=1000)
    uso = Uso(caja(), m, letra_px(m, caja()))
    assert 'make slides letra-cajas' in uso.problema


def test_referencias_cuenta_cada_imagen_propia_de_cada_mazo(tmp_path):
    (tmp_path / 'cap99-prueba.qmd').write_text(
        textwrap.dedent("""\
            ![](img/cap99/grafica-a.png){fig-alt="a"}
            ![](img/cap99/fig-99-1.png)
            ![](img/cap98/esquema-red-b.png){style="max-height: 60vh"}
            ![](img/cap99/grafica-a.png)
        """),
        encoding='utf-8',
    )
    assert referencias(tmp_path) == {
        ('cap99-prueba.html', 'img/cap99/grafica-a.png'): 2,
        ('cap99-prueba.html', 'img/cap98/esquema-red-b.png'): 1,
    }


def test_medir_modulo_anota_el_texto_visible_mas_chico_de_cada_imagen_propia(tmp_path, monkeypatch, capsys):
    paquete = tmp_path / 'figuras_de_prueba'
    paquete.mkdir()
    (paquete / '__init__.py').write_text('', encoding='utf-8')
    (paquete / 'cap99.py').write_text(
        textwrap.dedent("""\
            import pathlib
            import sys

            import matplotlib as mpl
            from matplotlib.figure import Figure

            mpl.rcParams['font.size'] = 31  # el rc_context lo deshace al terminar

            def main():
                carpeta = pathlib.Path(sys.argv[1])
                fig = Figure(figsize=(4, 2))
                fig.text(0.1, 0.1, 'chica', fontsize=10)
                fig.text(0.5, 0.5, 'grande', fontsize=20)
                fig.text(0.5, 0.8, 'oculta', fontsize=5, visible=False)
                fig.text(0.8, 0.8, '   ', fontsize=4)
                fig.savefig(carpeta / 'grafica-a.png', dpi=100)
                fig.savefig(carpeta / 'otra.png', dpi=100)
                print('pico en 3 ms')

            if __name__ == '__main__':
                main()
        """),
        encoding='utf-8',
    )
    monkeypatch.syspath_prepend(str(tmp_path))
    letra_antes = mpl.rcParams['font.size']

    medidas = medir_modulo('cap99', tmp_path, paquete='figuras_de_prueba')

    assert medidas == {'grafica-a.png': Medida(ppp=100.0, min_pt=10.0, texto='chica', ancho_px=400, alto_px=200)}
    assert (tmp_path / 'otra.png').exists()
    assert mpl.rcParams['font.size'] == letra_antes
    assert capsys.readouterr().out == ''
