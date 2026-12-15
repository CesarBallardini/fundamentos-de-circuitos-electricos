"""Fixtures de las soluciones de los problemas: las mismas de los ejercicios resueltos (spice, octave_tests, cajas)."""

import importlib.util
import pathlib

_ruta = pathlib.Path(__file__).resolve().parents[2] / 'exercises' / 'src' / 'conftest.py'
_spec = importlib.util.spec_from_file_location('conftest_ejercicios', _ruta)
_ejercicios = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ejercicios)

spice = _ejercicios.spice
octave_tests = _ejercicios.octave_tests
cajas = _ejercicios.cajas
