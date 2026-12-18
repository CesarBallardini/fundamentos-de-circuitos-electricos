function ejemplo_9_10()
  % Ejemplo 9.10 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 393): impedancia de entrada a 50 rad/s.
  % Figura 9.23 a 50 rad/s: Zent = -j10 + (3 - j2) || (8 + j10) Ω.
  % Respuesta del libro: Zent = 3.22 - j11.07 Ω.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  omega = 50;
  Z1 = 1 / (1j * omega * 2e-3);       % -j10 Ω
  Z2 = 3 + 1 / (1j * omega * 10e-3);  % 3 - j2 Ω
  Z3 = 1j * omega * 0.2 + 8;          % 8 + j10 Ω
  imprimir_fasor('Zent', Z1 + par([Z2 Z3]), ' Ω');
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
