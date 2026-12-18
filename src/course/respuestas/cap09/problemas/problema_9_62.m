function problema_9_62()
  % Problema 9.62 (Alexander y Sadiku, 3.ª ed., sección 9.7): impedancia de entrada con una fuente dependiente.
  % Con una corriente de prueba I: v = 50 I y V = I (50 + j20 - j100) + 2v.
  omega = 1e4;
  I = 1;   % corriente de prueba
  v = 50 * I;
  V = I * (50 + 1j * omega * 2e-3 + 1 / (1j * omega * 1e-6)) + 2 * v;
  imprimir_fasor('Zen', V / I, ' Ω');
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
