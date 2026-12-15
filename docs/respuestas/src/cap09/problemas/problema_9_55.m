function problema_9_55()
  % Problema 9.55 (Alexander y Sadiku, 3.ª ed., sección 9.5): una impedancia desconocida.
  % IZ = Vo/j8; LCK en b da Vb; Z = (Vb - Vo)/IZ.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  Vo = 4;
  Iz = Vo / 8j;
  Vb = (fasor(20, -90) / 12 - Iz) / (1 / 12 + 1 / -4j);   % LCK en b
  imprimir_fasor('Z', (Vb - Vo) / Iz, ' Ω');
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
