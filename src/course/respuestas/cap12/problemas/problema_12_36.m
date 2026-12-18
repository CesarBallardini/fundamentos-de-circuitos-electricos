function problema_12_36()
  % Problema 12.36 (Alexander y Sadiku, 3.ª ed., sección 12.7): línea que entrega 1 MVA a 4200 V.
  % Ia = conj(Sc/3/VAN); S fuente = Sc + 3 |Ia|^2 Zl; Van = VAN + Ia Zl.
  vp = 4200 / sqrt(3);
  s_carga = 1e6 * fasor(1, acos(0.75) * 180 / pi);
  ia = conj(s_carga / 3 / vp);
  zl = 4 + 1j;
  imprimir_fasor('a) S carga', s_carga, 'VA');
  imprimir_fasor('a) S fuente', s_carga + 3 * abs(ia)^2 * zl, 'VA');
  printf('b) P línea = %.6g W\n', 3 * abs(ia)^2 * real(zl));
  printf('c) VL fuente = %.6g V\n', sqrt(3) * abs(vp + ia * zl));
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
