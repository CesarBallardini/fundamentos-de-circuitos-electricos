function problema_9_16()
  % Problema 9.16 (Alexander y Sadiku, 3.ª ed., sección 9.3): fasores de tres señales.
  % sen x = cos(x - 90°); en c) 4 cos 2t + 3 sen 2t tiene fasor 4 - j3.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  imprimir_fasor('a) fasor', fasor(-10, 75), '');
  imprimir_fasor('b) fasor', fasor(5, -10 - 90), '');
  imprimir_fasor('c) fasor', 4 + fasor(3, -90), '');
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
