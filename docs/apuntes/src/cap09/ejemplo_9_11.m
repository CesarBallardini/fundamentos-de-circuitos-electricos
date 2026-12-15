function ejemplo_9_11()
  % Ejemplo 9.11 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 394): tensión de salida con un divisor de impedancias.
  % Figura 9.25: divisor de tensión entre 60 Ω y -j25 || j20 = j100 Ω.
  % Respuesta del libro: vo = 17.15 cos(4t + 15.96°) V.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  omega = 4;
  Zp = par([1 / (1j * omega * 10e-3), 1j * omega * 5]);   % -j25 || j20 = j100 Ω
  imprimir_fasor('Vo', fasor(20, -15) * Zp / (60 + Zp), ' V');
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
