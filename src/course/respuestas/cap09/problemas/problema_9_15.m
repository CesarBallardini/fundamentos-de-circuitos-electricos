function problema_9_15()
  % Problema 9.15 (Alexander y Sadiku, 3.ª ed., sección 9.3): determinantes de matrices complejas.
  % Determinantes con det().
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  A = [10 + 6j, 2 - 3j; -5, -1 + 1j];
  B = [fasor(20, -30), -fasor(4, -10); fasor(16, 0), fasor(3, 45)];
  C = [1 - 1j, -1j, 0; 1j, 1, -1j; 1, 1j, 1 + 1j];
  imprimir_fasor('a) z', det(A), '');
  imprimir_fasor('b) z', det(B), '');
  imprimir_fasor('c) z', det(C), '');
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
