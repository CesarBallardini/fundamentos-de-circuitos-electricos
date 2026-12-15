function problema_9_88()
  % Problema 9.88 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): una serie a 250 Hz y a 125 Hz.
  % A la mitad de la frecuencia, XL se reduce a la mitad y cada XC se duplica.
  XL = 30; XC = 20;   % a 250 Hz
  imprimir_fasor('a) Z', 120 + 1j * (XL - 2 * XC), ' Ω');
  imprimir_fasor('b) Z', 120 + 1j * (XL / 2 - 2 * (2 * XC)), ' Ω');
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
