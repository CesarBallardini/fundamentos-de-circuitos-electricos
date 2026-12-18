function problema_12_31()
  % Problema 12.31 (Alexander y Sadiku, 3.ª ed., sección 12.7): delta de 6 kW por fase y su corrección del fp.
  % Zp = VL^2/conj(Sfase); IL = sqrt(3) VL/|Zp|; C = Qfase/(ω VL^2).
  s_fase = 6000 / 0.8 * fasor(1, acos(0.8) * 180 / pi);
  zp = 240^2 / conj(s_fase);
  imprimir_fasor('a) Zp', zp, 'Ω');
  printf('b) IL = %.6g A\n', sqrt(3) * 240 / abs(zp));
  printf('c) C = %.6g F\n', imag(s_fase) / (2 * pi * 60 * 240^2));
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
