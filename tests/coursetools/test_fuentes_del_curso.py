"""Pruebas del hook que publica el código del curso (src/course/) en <parte>/src/."""

from coursetools.hooks.fuentes_del_curso import fuentes


def test_publica_el_codigo_y_deja_afuera_lo_generado_lo_oculto_y_el_markdown(tmp_path):
    archivos = [
        'apuntes/cap03/ejemplo_3_1.py',
        'respuestas/cap03/problemas/problema_3_1.cir',
        'respuestas/cap03/inventario.json',
        'respuestas/cap03/desarrollo/problema_3_1.md',
        'respuestas/cap03/__pycache__/soluciones_cap03.cpython-314.pyc',
        'apuntes/cap03/.oculto',
    ]
    for archivo in archivos:
        ruta = tmp_path / archivo
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_text('x\n', encoding='utf-8')
    assert [destino for destino, _ in fuentes(tmp_path)] == [
        'apuntes/src/cap03/ejemplo_3_1.py',
        'respuestas/src/cap03/inventario.json',
        'respuestas/src/cap03/problemas/problema_3_1.cir',
    ]
