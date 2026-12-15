function problema_9_66()
  % Problema 9.66 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia total y tensión entre dos nodos.
  % Dos divisores de tensión; Vab = Va - Vb.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  Vs = fasor(60, 90);
  Va = Vs * -5j / (20 - 5j);
  Vb = Vs * 40 / (40 + 10j);
  imprimir_fasor('ZT', par([20 - 5j, 40 + 10j]), ' Ω');
  imprimir_fasor('Vab', Va - Vb, ' V');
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
