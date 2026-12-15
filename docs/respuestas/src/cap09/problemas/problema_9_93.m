function problema_9_93()
  % Problema 9.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): corriente de una carga tras una línea.
  % Todo en serie: IL = Vs/(Zs + 2 Zl + ZL).
  Zs = 1 + 0.5j; Zl = 0.4 + 0.3j; ZL = 23.2 + 18.9j;
  imprimir_fasor('IL', 115 / (Zs + 2 * Zl + ZL), ' A');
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
