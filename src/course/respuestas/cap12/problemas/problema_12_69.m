function problema_12_69()
  % Problema 12.69 (Alexander y Sadiku, 3.ª ed., sección 12.10): tres cargas balanceadas a 208 V y su línea.
  % S = suma de las potencias; IL = |S|/(sqrt(3) VL); S fuente = S + 3 IL^2 Zl.
  s = 16e3 * fasor(1, acos(0.85) * 180 / pi) + 12e3 * fasor(1, acos(0.6) * 180 / pi) + 8e3;
  il = abs(s) / (sqrt(3) * 208);
  printf('IL = %.6g A\n', il);
  imprimir_fasor('S cargas', s, 'VA');
  imprimir_fasor('S fuente', s + 3 * il^2 * (0.4 - 0.8j), 'VA');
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
