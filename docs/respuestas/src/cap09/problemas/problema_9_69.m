function problema_9_69()
  % Problema 9.69 (Alexander y Sadiku, 3.ª ed., sección 9.7): una escalera dada con admitancias.
  % En paralelo las admitancias se suman; en serie, la inversa de la suma de inversas.
  serie = @(y) 1 / sum(1 ./ y);   % admitancias en serie: serie([Y1 Y2 ...])
  Yb = 1j + serie([-2j, 4]);        % la admitancia conectada a b
  Ya = 5j + serie([1, -3j, Yb]);    % la admitancia conectada a a
  imprimir_fasor('Yeq', serie([2, Ya]), ' S');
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
