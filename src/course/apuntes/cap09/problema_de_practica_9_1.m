function problema_de_practica_9_1()
  % Problema de práctica 9.1 (Alexander y Sadiku, 3.ª ed., sección 9.2, p. 375): los parámetros de una senoide.
  % 5 sen(4πt − 60°): amplitud 5, fase −60° (del seno), ω = 4π rad/s, T = 2π/ω y f = 1/T. En coseno,
  % sen x = cos(x − 90°) da 5 cos(4πt − 150°).
  %
  % Respuesta del libro: 5, −60°, 12.57 rad/s, 0.5 s, 2 Hz.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 4 * pi;
  T = 2 * pi / omega;
  printf('amplitud = %.6g\n', 5);
  printf('φ = %.6g °\n', -60);
  printf('ω = %.6g rad/s\n', omega);
  printf('T = %.6g s\n', T);
  printf('f = %.6g Hz\n', 1 / T);
  printf('φ en coseno = %.6g °\n', -60 - 90);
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
