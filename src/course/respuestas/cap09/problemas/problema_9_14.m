function problema_9_14()
  % Problema 9.14 (Alexander y Sadiku, 3.ª ed., sección 9.3): tres expresiones con complejos.
  % Álgebra de complejos; sqrt da la raíz principal.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  a = ((5 - 6j) - (2 + 8j)) / ((-3 + 4j) * (5 - 1j) + (4 - 6j));
  b = (fasor(240, 75) + fasor(160, -30)) * (60 - 80j) / ((67 + 84j) * fasor(20, 32));
  c = ((10 + 20j) / (3 + 4j))^2 * sqrt((10 + 5j) * (16 - 20j));   % raíz principal
  imprimir_fasor('a) z', a, '');
  imprimir_fasor('b) z', b, '');
  imprimir_fasor('c) z', c, '');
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
