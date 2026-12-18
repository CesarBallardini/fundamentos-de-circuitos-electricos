function problema_9_79()
  % Problema 9.79 (Alexander y Sadiku, 3.ª ed., sección 9.8): una escalera de tres etapas.
  % Se recorre la escalera desde la salida (Vo = 1) hacia la entrada.
  H = escalera([20 40 30], [10j 30j 60j]);
  desfase = angle(H) * 180 / pi;
  if desfase > 0
    tipo = 'adelanto';
  else
    tipo = 'atraso';
  end
  imprimir_fasor('Vo/Vi', H, '');
  printf('a) desfase = %.6g °\n', desfase);
  printf('b) tipo = %s\n', tipo);
  printf('c) |Vo| = %.6g V\n', 120 * abs(H));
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

function H = escalera(series, derivaciones)
  % Vo/Vi de una escalera: series(k) seguida de derivaciones(k) a tierra; la salida es la última derivación.
  % Se recorre desde la salida (Vo = 1, sin carga) hacia la entrada.
  v = 1; i = 0;
  for k = numel(series):-1:1
    i = i + v / derivaciones(k);
    v = v + i * series(k);
  end
  H = 1 / v;
end
