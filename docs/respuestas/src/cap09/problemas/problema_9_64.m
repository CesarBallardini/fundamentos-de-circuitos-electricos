function problema_9_64()
  % Problema 9.64 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia total y corriente.
  % ZT = 4 + (-j10) || (6 + j8) Ω; I = V/ZT.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  ZT = 4 + par([-10j, 6 + 8j]);
  imprimir_fasor('ZT', ZT, ' Ω');
  imprimir_fasor('I', fasor(30, 90) / ZT, ' A');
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
