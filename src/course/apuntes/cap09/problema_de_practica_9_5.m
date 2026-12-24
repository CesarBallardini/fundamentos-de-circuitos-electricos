function problema_de_practica_9_5()
  % Problema de práctica 9.5 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 383): del fasor a la senoide.
  % a) V = −10∠30° V = 10∠210° V (= 10∠−150° V): v = 10 cos(ωt + 210°) V.
  % b) I = j(5 − j12) A = 12 + j5 A = 13∠22.62° A: i = 13 cos(ωt + 22.62°) A.
  %
  % Respuesta del libro: a) v(t) = 10 cos(ωt + 210°) V; b) i(t) = 13 cos(ωt + 22.62°) A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  imprimir_fasor('a) V', -fasor(10, 30), ' V');
  imprimir_fasor('b) I', 1j * (5 - 12j), ' A');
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
