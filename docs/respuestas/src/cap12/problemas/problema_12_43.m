function problema_12_43()
  % Problema 12.43 (Alexander y Sadiku, 3.ª ed., sección 12.7): potencia de las dos cargas del problema 12.15.
  % Zc = ZΔ/3 || ZY; Ia = Vp/(Zl + Zc); S = 3 |Ia|^2 Zc.
  zc = par((24 - 30j) / 3, 12 + 5j);
  ia = 210 / sqrt(3) / ((1 + 1j) + zc);
  imprimir_fasor('S cargas', 3 * abs(ia)^2 * zc, 'VA');
end

function z = par(varargin)
  % Impedancia equivalente de impedancias en paralelo: par(Z1, Z2, ...).
  z = 1 / sum(1 ./ [varargin{:}]);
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
