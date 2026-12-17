function problema_12_22()
  % Problema 12.22 (Alexander y Sadiku, 3.ª ed., sección 12.5): una delta y una estrella en paralelo.
  % El enunciado no da ZY: se toma 4 + j6 Ω, el dato de la edición en inglés.
  % Van = Vab/(sqrt(3) a 30°); Ia = Van/(2 + (ZΔ/3 || ZY)).
  z_y = 4 + 6j;                               % falta en el enunciado
  van = 208 / fasor(sqrt(3), 30);
  il = van / (2 + par((12 - 15j) / 3, z_y)) * fasor(1, [0 -120 120]);
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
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
