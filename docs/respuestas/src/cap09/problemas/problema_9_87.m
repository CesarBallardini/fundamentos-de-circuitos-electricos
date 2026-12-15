function problema_9_87()
  % Problema 9.87 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tres ramas en paralelo a 2 kHz.
  % Paralelo de 50 - j39.79 Ω, 80 + j125.7 Ω y 100 Ω.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  omega = 2 * pi * 2e3;
  imprimir_fasor('Z', par([50 + 1 / (1j * omega * 2e-6), 1j * omega * 10e-3 + 80, 100]), ' Ω');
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
