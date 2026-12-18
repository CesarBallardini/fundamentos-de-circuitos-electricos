function problema_9_39()
  % Problema 9.39 (Alexander y Sadiku, 3.ª ed., sección 9.5): impedancia equivalente y corriente.
  % Zeq = 4 + j20 + 16 || j11 Ω; I = V/Zeq.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  Zeq = 4 + 20j + par([16, -14j + 25j]);
  imprimir_fasor('Zeq', Zeq, ' Ω');
  imprimir_fasor('I', 12 / Zeq, ' A');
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
