function problema_9_37()
  % Problema 9.37 (Alexander y Sadiku, 3.ª ed., sección 9.5): admitancia de tres elementos en paralelo.
  % Las admitancias en paralelo se suman.
  imprimir_fasor('Y', 1 / 4 + 1 / 8j + 1 / -10j, ' S');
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
