function problema_9_54()
  % Problema 9.54 (Alexander y Sadiku, 3.ª ed., sección 9.5): la fuente que da una corriente de carga dada.
  % Desde la carga: Vc = Io (1 - j1), LCK en c y la corriente vuelve a b por (2 - j2) || j4.
  Io = 2;
  Vc = Io * (1 - 1j);
  I_fuente = Vc / 2j + Io;   % sale de b, atraviesa la fuente y llega a c
  Vb = -I_fuente / (1 / (2 - 2j) + 1 / 4j);
  imprimir_fasor('Vs', Vb - Vc, ' V');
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
