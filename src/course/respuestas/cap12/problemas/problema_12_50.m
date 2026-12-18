function problema_12_50()
  % Problema 12.50 (Alexander y Sadiku, 3.ª ed., sección 12.7): la segunda de dos estrellas en paralelo.
  % S2 = S - S1; Z2 = Vp^2/conj(S2/3).
  s2 = 8e3 * fasor(1, acos(0.6) * 180 / pi) - 3e3;
  imprimir_fasor('S2', s2, 'VA');
  imprimir_fasor('Z2', (240 / sqrt(3))^2 / conj(s2 / 3), 'Ω');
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
