function problema_9_45()
  % Problema 9.45 (Alexander y Sadiku, 3.ª ed., sección 9.5): dos divisores de corriente.
  % Dos divisores de corriente; el 2 Ω en serie con la fuente de corriente no influye.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  Zc = par([-2j, 2]);                      % la impedancia conectada a c
  I_rama = 5 * -2j / (-2j + 4j + Zc);      % la parte de los 5 A que va de b hacia c
  imprimir_fasor('Io', I_rama * -2j / (-2j + 2), ' A');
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
