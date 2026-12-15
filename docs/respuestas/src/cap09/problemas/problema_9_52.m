function problema_9_52()
  % Problema 9.52 (Alexander y Sadiku, 3.ª ed., sección 9.5): la fuente de corriente que da una tensión dada.
  % Ib desde Vo, Va = Vo - j5 Ib y LCK en a.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  Vo = fasor(8, 30);
  Ib = Vo * (1 / 5 + 1 / 5j);   % la que baja por 5 Ω y j5 Ω
  Va = Vo + Ib * -5j;
  imprimir_fasor('Is', Va / 10 + Ib, ' A');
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
