function problema_12_35()
  % Problema 12.35 (Alexander y Sadiku, 3.ª ed., sección 12.7): una delta y una estrella en paralelo a 230 V.
  % Zeq = (ZΔ/3) || ZY; IL = Vp/|Zeq|; S = 3 Vp^2/conj(Zeq); fp = P/|S|.
  zeq = par((60 + 30j) / 3, 40 + 10j);
  vp = 230 / sqrt(3);
  s = 3 * vp^2 / conj(zeq);
  printf('a) IL = %.6g A\n', vp / abs(zeq));
  imprimir_fasor('b) S', s, 'VA');
  printf('c) fp = %.6g\n', real(s) / abs(s));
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
