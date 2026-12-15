function problema_9_10()
  % Problema 9.10 (Alexander y Sadiku, 3.ª ed., sección 9.3): suma, producto y cociente de tres complejos.
  % z1 = 6 - j8, z2 = 10∠-30°, z3 = 8 e^(-j120°).
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  z1 = 6 - 8j; z2 = fasor(10, -30); z3 = fasor(8, -120);
  imprimir_fasor('a) z', z1 + z2 + z3, '');
  imprimir_fasor('b) z', z1 * z2 / z3, '');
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
