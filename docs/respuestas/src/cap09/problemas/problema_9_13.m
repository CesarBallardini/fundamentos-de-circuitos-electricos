function problema_9_13()
  % Problema 9.13 (Alexander y Sadiku, 3.ª ed., sección 9.3): tres evaluaciones con complejos.
  % Álgebra de complejos; el determinante con det().
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  D = [2 + 3j, -2j; -2j, 8 - 5j];
  imprimir_fasor('a) z', (2 + 3j) / (1 - 6j) + (7 - 8j) / (-5 + 11j), '');
  imprimir_fasor('b) z', fasor(5, 10) * fasor(10, -40) / (fasor(4, -80) * fasor(-6, 50)), '');
  imprimir_fasor('c) z', det(D), '');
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
