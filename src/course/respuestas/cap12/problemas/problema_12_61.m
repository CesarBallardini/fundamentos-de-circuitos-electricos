function problema_12_61()
  % Problema 12.61 (Alexander y Sadiku, 3.ª ed., sección 12.9): capacitores en delta y estrella de 10 + j15 Ω.
  % Zp = (ZΔ/3) || ZY; Ia = Van/(Zl + Zp); VBN = Ia Zp a -120°.
  zp = par(-36j / 3, 10 + 15j);
  ia = 240 / ((4 + 3j) + zp);
  imprimir_fasor('IaA', ia, 'A');
  imprimir_fasor('VBN', ia * zp * fasor(1, -120), 'V');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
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
