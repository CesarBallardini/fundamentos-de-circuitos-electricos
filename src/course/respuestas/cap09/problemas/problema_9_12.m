function problema_9_12()
  % Problema 9.12 (Alexander y Sadiku, 3.ª ed., sección 9.3): operaciones con dos fasores y sus conjugados.
  % X = 8∠40°, Y = 10∠-30°; conj() cambia el signo del ángulo.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  X = fasor(8, 40); Y = fasor(10, -30);
  imprimir_fasor('a) z', (X + Y) * conj(X), '');
  imprimir_fasor('b) z', conj(X - Y), '');
  imprimir_fasor('c) z', (X + Y) / X, '');
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end
