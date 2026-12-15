function problema_9_75()
  % Problema 9.75 (Alexander y Sadiku, 3.ª ed., sección 9.8): un circuito que pasa de seno a coseno.
  % Dos etapas C serie y R en derivación con 1/(omega C) = R: Vo/Vi = j/3; vo = H (1∠-90°) = 1/3∠0°.
  omega = 1e3; R = 1e3; C = 1e-6;
  Zc = 1 / (1j * omega * C);
  H = escalera([Zc Zc], [R R]);
  printf('ω = %.6g rad/s\n', omega);
  printf('R = %.6g kΩ\n', R / 1e3);
  printf('C = %.6g µF\n', C * 1e6);
  imprimir_fasor('Vo/Vi', H, '');
  printf('vo(t) con vi = sen ωt = %s\n', '$\tfrac{1}{3}\cos(1000t)$');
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
