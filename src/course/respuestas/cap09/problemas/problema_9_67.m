function problema_9_67()
  % Problema 9.67 (Alexander y Sadiku, 3.ª ed., sección 9.7): admitancias de entrada de dos redes.
  % a) 60 + j20 || (60 - j80) Ω; b) -j50 + 30 || 60 || (40 + j10) Ω; Y = 1/Z.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  omega = 1e3;
  Za = 60 + par([1j * omega * 20e-3, 60 + 1 / (1j * omega * 12.5e-6)]);
  Zb = 1 / (1j * omega * 20e-6) + par([30, 60, 40 + 1j * omega * 10e-3]);
  imprimir_fasor('a) Yen', 1 / Za, ' S');
  imprimir_fasor('b) Yen', 1 / Zb, ' S');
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
