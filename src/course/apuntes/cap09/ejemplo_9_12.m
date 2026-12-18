function ejemplo_9_12()
  % Ejemplo 9.12 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 395): una delta dentro de la red.
  % Figura 9.28: la delta a-b-c pasa a estrella y Z = 12 + Zan + (Zbn - j3) || (Zcn + 8 + j6) Ω.
  % Respuesta del libro: I = 3.666∠-4.204° A.
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  Zab = 4j; Zac = 2 - 4j; Zbc = 8;
  suma = Zab + Zac + Zbc;
  Zan = Zab * Zac / suma; Zbn = Zab * Zbc / suma; Zcn = Zac * Zbc / suma;   % estrella equivalente
  Z = 12 + Zan + par([Zbn - 3j, Zcn + 8 + 6j]);
  imprimir_fasor('I', 50 / Z, ' A');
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
