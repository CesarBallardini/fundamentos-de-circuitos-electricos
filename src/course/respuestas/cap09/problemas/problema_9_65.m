function problema_9_65()
  % Problema 9.65 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia total y corriente de una fuente.
  % ZT = 2 + (4 - j6) || (3 + j4) Ω; I = V/ZT.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  ZT = 2 + par([4 - 6j, 3 + 4j]);
  imprimir_fasor('ZT', ZT, ' Ω');
  imprimir_fasor('I', fasor(120, 10) / ZT, ' A');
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
