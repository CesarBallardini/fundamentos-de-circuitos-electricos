function problema_12_38()
  % Problema 12.38 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de una estrella con neutro de 1 + j2 Ω.
  % Ia = 110/(Zl + Z); S = 3 |Ia|^2 Z (el neutro no lleva corriente).
  ia = 110 / ((1 + 2j) + (9 + 12j));
  imprimir_fasor('S carga', 3 * abs(ia)^2 * (9 + 12j), 'VA');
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
