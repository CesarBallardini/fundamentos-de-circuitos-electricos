function problema_9_56()
  % Problema 9.56 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia de entrada a 377 rad/s.
  % Z = 12 - j53.05 + (j22.62 || 40) Ω.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  omega = 377;
  imprimir_fasor('Zen', 12 + 1 / (1j * omega * 50e-6) + par([1j * omega * 60e-3, 40]), ' Ω');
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
