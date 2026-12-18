function ejemplo_12_5()
  % Ejemplo 12.5 (Alexander y Sadiku, 3.ª ed., sección 12.6, p. 519): corrientes de línea de un Δ-Y.
  % Estrella equivalente: Van = Vab/(sqrt(3) a 30°); Ia = Van/ZY y las otras giradas.
  % Respuesta del libro: Van = 121.24∠−30° V; Ia = 2.57∠−62° A, Ib = 2.57∠178° A, Ic = 2.57∠58° A (el libro imprime Ib a −178°, una errata de signo).
  van = fasor(210, 0) / fasor(sqrt(3), 30);   % estrella equivalente de la fuente en delta
  il = van / (40 + 25j) * fasor(1, [0 -120 120]);
  imprimir_fasor('Van', van, 'V');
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
