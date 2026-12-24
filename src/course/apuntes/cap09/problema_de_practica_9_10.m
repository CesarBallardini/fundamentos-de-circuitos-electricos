function problema_de_practica_9_10()
  % Problema de práctica 9.10 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 394): impedancia de entrada.
  % Figura 9.24 a ω = 10 rad/s: en serie con la entrada, 2 mF (−j50 Ω) y 20 Ω; después, 4 mF (−j25 Ω) en
  % derivación y, en paralelo con él, la rama de 2 H (j20 Ω) y 50 Ω. Zent = 20 − j50 + (−j25) ∥ (50 + j20).
  %
  % Respuesta del libro: 32.38 − j73.76 Ω.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 10;
  Z1 = 1 / (1j * omega * 2e-3);   % -j50 Ω
  Z2 = 1 / (1j * omega * 4e-3);   % -j25 Ω
  Z3 = 50 + 1j * omega * 2;       % 50 + j20 Ω
  paralelo = Z2 * Z3 / (Z2 + Z3);
  imprimir_fasor('Z2 ∥ Z3', paralelo, ' Ω');
  imprimir_fasor('Zent', Z1 + 20 + paralelo, ' Ω');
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
