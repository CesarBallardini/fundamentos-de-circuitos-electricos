function problema_de_practica_9_6()
  % Problema de práctica 9.6 (Alexander y Sadiku, 3.ª ed., sección 9.3, p. 384): la suma de dos tensiones.
  % v1 = −10 sen(ωt + 30°) V = 10 cos(ωt + 120°) V y v2 = 20 cos(ωt − 45°) V: V = V1 + V2.
  %
  % Respuesta del libro: v(t) = 10.66 cos(ωt − 30.95°) V.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  V1 = -fasor(10, 30 - 90);    % -10 sen(wt + 30°) = 10 cos(wt + 120°)
  V2 = fasor(20, -45);
  imprimir_fasor('V1', V1, ' V');
  imprimir_fasor('V2', V2, ' V');
  imprimir_fasor('V', V1 + V2, ' V');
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
