"""Pruebas de coursetools.construir_octave_lite y coursetools.hooks.octave_lite, sin red: las descargas son falsas."""

import hashlib
import io
import json
import os
import tarfile
import types
from typing import cast

import pytest
from mkdocs.config.defaults import MkDocsConfig
from mkdocs.exceptions import PluginError

from coursetools import construir_octave_lite as construir
from coursetools.hooks import octave_lite as octave_lite_hook


def _paquete(ficha):
    """Un .tar.bz2 mínimo con info/index.json, como el de un paquete de conda."""
    datos = json.dumps(ficha).encode()
    salida = io.BytesIO()
    with tarfile.open(fileobj=salida, mode='w:bz2') as tar:
        miembro = tarfile.TarInfo('info/index.json')
        miembro.size = len(datos)
        tar.addfile(miembro, io.BytesIO(datos))
    return salida.getvalue()


def _descarga(datos, pedidos):
    """Un urlopen falso que anota la dirección pedida y devuelve `datos`."""

    def urlopen(url, timeout):
        pedidos.append(url)
        return io.BytesIO(datos)

    return urlopen


def _sin_descarga(url, timeout):
    raise AssertionError(f'no debía bajar {url}')


def test_sha256_de_un_archivo_leido_por_partes(tmp_path):
    datos = bytes(range(256)) * 10_000  # 2.5 MB: más de una parte de 1 MiB
    archivo = tmp_path / 'paquete.tar.bz2'
    archivo.write_bytes(datos)
    assert construir.sha256_de(archivo) == hashlib.sha256(datos).hexdigest()


def test_canal_local_rechaza_una_suma_errada(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, 'CACHE', tmp_path)
    datos = _paquete({'name': 'octave', 'version': '10.3.0'})
    monkeypatch.setattr(construir, 'OCTAVE_SHA256', hashlib.sha256(datos).hexdigest())
    pedidos = []
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _descarga(datos + b'x', pedidos))
    with pytest.raises(SystemExit, match='suma SHA-256'):
        construir.canal_local()
    assert pedidos == [construir.OCTAVE_URL]
    assert not (tmp_path / 'canal' / construir.SUBDIR / construir.OCTAVE_PAQUETE).exists()


def test_canal_local_con_el_paquete_y_sus_indices(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, 'CACHE', tmp_path)
    datos = _paquete({'name': 'octave', 'version': '10.3.0', 'subdir': construir.SUBDIR})
    suma = hashlib.sha256(datos).hexdigest()
    monkeypatch.setattr(construir, 'OCTAVE_SHA256', suma)
    pedidos = []
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _descarga(datos, pedidos))
    canal = construir.canal_local()
    assert canal == tmp_path / 'canal'
    assert pedidos == [construir.OCTAVE_URL]
    assert (canal / construir.SUBDIR / construir.OCTAVE_PAQUETE).read_bytes() == datos
    indice = json.loads((canal / construir.SUBDIR / 'repodata.json').read_text(encoding='utf-8'))
    assert indice['info'] == {'subdir': construir.SUBDIR}
    assert indice['repodata_version'] == 1
    assert indice['packages'] == {
        construir.OCTAVE_PAQUETE: {
            'name': 'octave',
            'version': '10.3.0',
            'subdir': construir.SUBDIR,
            'sha256': suma,
            'md5': hashlib.md5(datos, usedforsecurity=False).hexdigest(),
            'size': len(datos),
        }
    }
    noarch = json.loads((canal / 'noarch' / 'repodata.json').read_text(encoding='utf-8'))
    assert noarch == {'info': {'subdir': 'noarch'}, 'packages': {}, 'packages.conda': {}, 'repodata_version': 1}
    # Con el paquete ya en el canal y su suma correcta, no lo vuelve a bajar.
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _sin_descarga)
    assert construir.canal_local() == canal
    # Si el paquete del canal está dañado, sí.
    (canal / construir.SUBDIR / construir.OCTAVE_PAQUETE).write_bytes(b'roto')
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _descarga(datos, pedidos))
    construir.canal_local()
    assert len(pedidos) == 2
    assert (canal / construir.SUBDIR / construir.OCTAVE_PAQUETE).read_bytes() == datos


def test_micromamba_verifica_la_suma(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, 'CACHE', tmp_path)
    monkeypatch.setattr(construir, 'plataforma', lambda: 'linux-64')
    datos = b'binario de micromamba'
    monkeypatch.setattr(construir, 'MICROMAMBA_SHA256', {'linux-64': hashlib.sha256(datos).hexdigest()})
    pedidos = []
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _descarga(b'otro binario', pedidos))
    with pytest.raises(SystemExit, match='micromamba: suma SHA-256'):
        construir.micromamba()
    assert not (tmp_path / 'bin' / 'micromamba').exists()
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _descarga(datos, pedidos))
    assert construir.micromamba() == tmp_path / 'bin'
    assert (tmp_path / 'bin' / 'micromamba').read_bytes() == datos
    assert pedidos[-1].endswith(f'/{construir.MICROMAMBA_VERSION}/micromamba-linux-64')
    monkeypatch.setattr(construir.urllib.request, 'urlopen', _sin_descarga)
    assert construir.micromamba() == tmp_path / 'bin'


@pytest.mark.parametrize(
    ('sistema', 'maquina', 'esperada'),
    [('win32', 'AMD64', 'win-64'), ('linux', 'x86_64', 'linux-64'), ('linux2', 'amd64', 'linux-64')],
)
def test_plataforma(monkeypatch, sistema, maquina, esperada):
    monkeypatch.setattr(construir, 'sys', types.SimpleNamespace(platform=sistema))
    monkeypatch.setattr(construir.platform, 'machine', lambda: maquina)
    assert construir.plataforma() == esperada


def test_plataforma_no_prevista(monkeypatch):
    monkeypatch.setattr(construir, 'sys', types.SimpleNamespace(platform='darwin'))
    monkeypatch.setattr(construir.platform, 'machine', lambda: 'arm64')
    with pytest.raises(SystemExit, match='plataforma no prevista'):
        construir.plataforma()


def test_huella_cambia_con_la_configuracion_pero_no_con_crlf(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, 'CONFIG', tmp_path)
    for nombre in construir.ARCHIVOS_CONFIG:
        (tmp_path / nombre).write_bytes(f'{nombre}\nsegunda línea\n'.encode())
    original = construir.huella()
    (tmp_path / 'environment.yml').write_bytes('environment.yml\r\nsegunda línea\r\n'.encode())
    assert construir.huella() == original
    (tmp_path / 'environment.yml').write_bytes(b'environment.yml\notra\n')
    cambiada = construir.huella()
    assert cambiada != original
    monkeypatch.setattr(construir, 'OCTAVE_SHA256', '0' * 64)
    assert construir.huella() != cambiada


def test_entorno_con_el_canal_local_primero(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, 'CONFIG', tmp_path / 'config')
    monkeypatch.setattr(construir, 'CACHE', tmp_path / 'cache')
    (tmp_path / 'config').mkdir()
    (tmp_path / 'cache').mkdir()
    entorno = '# Comentario.\nname: xeus-octave\nchannels:\n  - https://repo.prefix.dev/emscripten-forge-4x\n'
    (tmp_path / 'config' / 'environment.yml').write_text(entorno, encoding='utf-8')
    destino = construir.entorno_con_canal('http://127.0.0.1:8123')
    assert destino == tmp_path / 'cache' / 'environment.yml'
    assert destino.read_text(encoding='utf-8') == entorno.replace(
        'channels:\n', 'channels:\n  - http://127.0.0.1:8123\n'
    )
    (tmp_path / 'config' / 'environment.yml').write_text('name: x\n', encoding='utf-8')
    with pytest.raises(SystemExit, match='channels'):
        construir.entorno_con_canal('http://127.0.0.1:8123')


def test_corregir_canal(tmp_path):
    local = 'http://127.0.0.1:8123'
    meta = tmp_path / 'xeus' / 'kernels' / 'octave' / 'empack_env_meta.json'
    meta.parent.mkdir(parents=True)
    meta.write_text(json.dumps({'packages': [{'channel': local, 'name': 'octave'}]}), encoding='utf-8')
    construir.corregir_canal(tmp_path, local)
    publicada = construir.OCTAVE_URL.rsplit('/', 1)[0]
    assert json.loads(meta.read_text(encoding='utf-8')) == {'packages': [{'channel': publicada, 'name': 'octave'}]}
    # Si la dirección local queda en otro archivo del entorno, falla.
    (tmp_path / 'xeus' / 'otro.json').write_text(json.dumps({'url': local}), encoding='utf-8')
    with pytest.raises(SystemExit, match='Quedó la dirección local'):
        construir.corregir_canal(tmp_path, local)


def test_corregir_logos(tmp_path):
    carpeta = tmp_path / 'xeus' / 'kernels'
    carpeta.mkdir(parents=True)
    uno = carpeta / 'kernel.json'
    uno.write_text(
        json.dumps({'name': 'xoctave', 'resources': {'logo-32x32': 'kernels\\xoctave\\logo.png'}}), encoding='utf-8'
    )
    lista = carpeta / 'kernels.json'
    lista.write_text(json.dumps([{'resources': {'logo-svg': 'a\\b.svg'}}, 'otra cosa']), encoding='utf-8')
    sin_barras = carpeta / 'sin.json'
    sin_barras.write_text(
        '{"resources":  {"logo": "a/b.png"}}', encoding='utf-8'
    )  # con espacios de más: no se reescribe
    construir.corregir_logos(tmp_path)
    assert json.loads(uno.read_text(encoding='utf-8'))['resources'] == {'logo-32x32': 'kernels/xoctave/logo.png'}
    assert json.loads(lista.read_text(encoding='utf-8')) == [{'resources': {'logo-svg': 'a/b.svg'}}, 'otra cosa']
    assert sin_barras.read_text(encoding='utf-8') == '{"resources":  {"logo": "a/b.png"}}'


def _config(sitio):
    # Config.__new__ de mkdocs está anotado como «-> Config», así que pyright no ve que MkDocsConfig() da una
    # MkDocsConfig.
    config = cast('MkDocsConfig', MkDocsConfig())
    config['site_dir'] = str(sitio)
    return config


def test_hook_sin_el_sitio_de_octave(tmp_path, monkeypatch):
    monkeypatch.setattr(octave_lite_hook, 'DIST', tmp_path / 'dist')
    monkeypatch.delenv('MKDOCS_OCTAVE_OBLIGATORIO', raising=False)
    octave_lite_hook.on_post_build(_config(tmp_path / 'sitio'))
    assert not (tmp_path / 'sitio').exists()
    monkeypatch.setenv('MKDOCS_OCTAVE_OBLIGATORIO', '1')
    with pytest.raises(PluginError, match='make octave-lite'):
        octave_lite_hook.on_post_build(_config(tmp_path / 'sitio'))


def test_hook_copia_el_sitio_sin_mapas_ni_huella(tmp_path, monkeypatch):
    dist = tmp_path / 'dist'
    monkeypatch.setattr(octave_lite_hook, 'DIST', dist)
    for nombre in ('repl/index.html', 'build/app.js', 'build/app.js.map', 'xeus/octave.wasm', '.huella'):
        (dist / nombre).parent.mkdir(parents=True, exist_ok=True)
        (dist / nombre).write_text(nombre, encoding='utf-8')
    viejo = tmp_path / 'sitio' / 'octave' / 'viejo.js'
    viejo.parent.mkdir(parents=True)
    viejo.write_text('de un build anterior', encoding='utf-8')
    octave_lite_hook.on_post_build(_config(tmp_path / 'sitio'))
    copiados = sorted(p.relative_to(tmp_path / 'sitio' / 'octave').as_posix() for p in viejo.parent.rglob('*.*'))
    assert copiados == ['build/app.js', 'repl/index.html', 'xeus/octave.wasm']
    assert (viejo.parent / 'build' / 'app.js').read_text(encoding='utf-8') == 'build/app.js'


def test_copiar_con_enlace_duro_o_copia(tmp_path, monkeypatch):
    origen = tmp_path / 'origen.js'
    origen.write_text('contenido', encoding='utf-8')
    octave_lite_hook._copiar(str(origen), str(tmp_path / 'enlace.js'))
    assert os.stat(tmp_path / 'enlace.js').st_nlink == 2

    def sin_enlaces(origen, destino):
        raise OSError('el sistema de archivos no admite enlaces duros')

    monkeypatch.setattr(octave_lite_hook.os, 'link', sin_enlaces)
    octave_lite_hook._copiar(str(origen), str(tmp_path / 'copia.js'))
    assert (tmp_path / 'copia.js').read_text(encoding='utf-8') == 'contenido'
    assert os.stat(tmp_path / 'copia.js').st_nlink == 1
