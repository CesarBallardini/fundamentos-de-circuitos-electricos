function problema_12_21()
  % Problema 12.21 (Alexander y Sadiku, 3.ª ed., sección 12.5): IAC e Ib de un delta-delta de 230 V.
  % IAB = Vab/Z y las otras giradas; IAC = -ICA; Ib = IBC - IAB.
  ifase = 230 / (10 + 8j) * fasor(1, [0 -120 120]);   % IAB, IBC, ICA
  imprimir_fasor('a) IAC', -ifase(3), 'A');
  imprimir_fasor('b) Ib', ifase(2) - ifase(1), 'A');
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
