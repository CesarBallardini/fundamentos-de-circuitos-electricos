function problema_12_19()
  % Problema 12.19 (Alexander y Sadiku, 3.ª ed., sección 12.5): delta-delta de 173 V con 30 + j10 Ω.
  % IAB = Vab/Z; Ia = IAB - ICA, Ib = IBC - IAB, Ic = ICA - IBC.
  ifase = 173 / (30 + 10j) * fasor(1, [0 -120 120]);
  il = ifase - ifase([3 1 2]);
  imprimir_fasor('IAB', ifase(1), 'A');
  imprimir_fasor('IBC', ifase(2), 'A');
  imprimir_fasor('ICA', ifase(3), 'A');
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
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
