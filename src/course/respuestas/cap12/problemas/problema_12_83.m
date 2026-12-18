function problema_12_83()
  % Problema 12.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): motor de 120 hp y calefactor de 80 kW.
  % Pmotor = 120 746/0.95; S = Pmotor (1 + j tan(acos 0.707)) + 80 kW; IL = |S|/(sqrt(3) VL).
  p_motor = 120 * 746 / 0.95;
  s = p_motor * (1 + 1j * tan(acos(0.707))) + 80e3;
  imprimir_fasor('S', s, 'VA');
  printf('IL = %.6g A\n', abs(s) / (sqrt(3) * 480));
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
