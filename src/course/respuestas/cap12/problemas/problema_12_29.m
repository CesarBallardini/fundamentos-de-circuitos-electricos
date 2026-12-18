function problema_12_29()
  % Problema 12.29 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia compleja de una delta de 51 + j45 Ω.
  % Por fase: Ia = 120/(Zl + ZΔ/3); S = 3 |Ia|^2 ZΔ/3.
  z_y = (51 + 45j) / 3;
  ia = 120 / ((0.4 + 1.2j) + z_y);
  imprimir_fasor('S carga', 3 * abs(ia)^2 * z_y, 'VA');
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
