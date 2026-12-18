function problema_9_11()
  % Problema 9.11 (Alexander y Sadiku, 3.ª ed., sección 9.3): fasores de cuatro senoides.
  % sen x = cos(x - 90°); el signo menos queda en el fasor (un giro de 180°).
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  imprimir_fasor('a) V', fasor(21, -15), ' V');
  imprimir_fasor('b) I', fasor(-8, 70 - 90), ' mA');
  imprimir_fasor('c) V', fasor(120, -50 - 90), ' V');
  imprimir_fasor('d) I', fasor(-60, 10), ' mA');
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
