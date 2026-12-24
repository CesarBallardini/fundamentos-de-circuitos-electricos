function problema_de_practica_9_4()
  % Problema de práctica 9.4 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 382): de la senoide al fasor.
  % a) v = −7 cos(2t + 40°) V: el signo menos suma 180°, 7∠220° V (= 7∠−140° V).
  % b) i = 4 sen(10t + 10°) A: sen x = cos(x − 90°), 4∠−80° A.
  %
  % Respuesta del libro: a) V = 7∠220° V; b) I = 4∠−80° A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  imprimir_fasor('a) V', -fasor(7, 40), ' V');
  imprimir_fasor('b) I', fasor(4, 10 - 90), ' A');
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
