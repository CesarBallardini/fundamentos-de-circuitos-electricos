function ejemplo_9_2()
  % Ejemplo 9.2 (Alexander y Sadiku, 3.ª ed., sección 9.2, pp. 375–376): cuál de dos senoides se adelanta.
  % Fasores en coseno: V1 = -10∠50° = 10∠-130° y V2 = 12∠-100°; el ángulo de V2/V1 es el adelanto de v2.
  % Respuesta del libro: v2 adelanta a v1 en 30°.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  V1 = -fasor(10, 50);         % -10 cos(wt + 50°)
  V2 = fasor(12, -10 - 90);    % 12 sen(wt - 10°) = 12 cos(wt - 100°)
  imprimir_fasor('V1', V1, ' V');
  imprimir_fasor('V2', V2, ' V');
  printf('adelanto de v2 sobre v1 = %.6g °\n', angle(V2 / V1) * 180 / pi);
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
