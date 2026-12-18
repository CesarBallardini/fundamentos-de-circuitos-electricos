function ejemplo_9_4()
  % Ejemplo 9.4 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 382): fasores de dos senoides.
  % a) 6 cos(50t - 40°) A da 6∠-40° A; b) -4 sen(30t + 50°) = 4 cos(30t + 140°) V da 4∠140° V.
  % Respuesta del libro: a) I = 6∠-40° A; b) V = 4∠140° V.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  I = fasor(6, -40);
  V = fasor(4, 50 + 90);   % -4 sen(30t + 50°) = 4 cos(30t + 140°)
  imprimir_fasor('a) I', I, ' A');
  imprimir_fasor('b) V', V, ' V');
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
