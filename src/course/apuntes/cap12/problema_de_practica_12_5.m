function problema_de_practica_12_5()
  % Problema de práctica 12.5 (Alexander y Sadiku, 3.ª ed., sección 12.6, p. 519): un Δ-Y balanceado.
  % Estrella equivalente de la fuente: Van = Vab/(1 − a²); por fase, Ia = Van/ZY.
  % Respuesta del libro: 7.21∠−66.34°, 7.21∠−173.66°, 7.21∠53.66° A (errata: 7.21∠173.66° A).
  a = fasor(1, 120);
  van = fasor(240, 15) / (1 - a^2);
  ia = van / (12 + 15j);
  imprimir_fasor('Van', van, 'V');
  imprimir_fasor('Ia', ia, 'A');
  imprimir_fasor('Ib', ia * a^2, 'A');
  imprimir_fasor('Ic', ia * a, 'A');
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
