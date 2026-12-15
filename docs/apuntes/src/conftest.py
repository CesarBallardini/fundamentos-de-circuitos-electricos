"""Fixtures de los archivos sueltos de los ejemplos del libro: las mismas de los ejercicios resueltos."""

import importlib.util
import pathlib

_ruta = pathlib.Path(__file__).resolve().parents[2] / 'exercises' / 'src' / 'conftest.py'
_spec = importlib.util.spec_from_file_location('conftest_ejercicios', _ruta)
_ejercicios = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ejercicios)

spice = _ejercicios.spice
octave_tests = _ejercicios.octave_tests
cajas = _ejercicios.cajas
