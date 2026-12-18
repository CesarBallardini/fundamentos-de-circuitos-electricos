function problema_9_9()
  % Problema 9.9 (Alexander y Sadiku, 3.ª ed., sección 9.3): complejos en forma polar.
  % Sumas en rectangular; productos y cocientes con los complejos.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  imprimir_fasor('a) z', fasor(5, 30) * (6 - 8j + fasor(3, 60) / (2 + 1j)), '');
  imprimir_fasor('b) z', fasor(10, 60) * fasor(35, -50) / ((2 + 6j) - (5 + 1j)), '');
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
