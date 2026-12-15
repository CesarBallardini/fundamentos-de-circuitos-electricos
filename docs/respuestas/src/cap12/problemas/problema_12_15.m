function problema_12_15()
  % Problema 12.15 (Alexander y Sadiku, 3.ª ed., sección 12.4): delta y estrella en paralelo con líneas de 1 + j1 Ω.
  % Por fase: Z = Zl + (ZΔ/3 || ZY); Ia = (210/sqrt(3))/Z.
  ia = 210 / sqrt(3) / ((1 + 1j) + par((24 - 30j) / 3, 12 + 5j));
  printf('IL = %.6g A\n', abs(ia));
  imprimir_fasor('Ia', ia, 'A');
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
