function problema_de_practica_9_12()
  % Problema de práctica 9.12 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 396): una delta dentro de la red.
  % Figura 9.30: la fuente de 30∠0° V alimenta el nodo superior a; a-b: j4 Ω, a-c: −j3 Ω, b-c: 8 + j5 Ω forman
  % una delta; b-referencia: 5 − j2 Ω y c-referencia: 10 Ω. La delta pasa a estrella (centro n) y el circuito se
  % reduce con serie y paralelo: Z = Zan + (Zbn + 5 − j2) ∥ (Zcn + 10), I = 30/Z.
  %
  % Respuesta del libro: 6.364∠3.802° A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  Zab = 4j; Zac = -3j; Zbc = 8 + 5j;
  suma = Zab + Zac + Zbc;           % 8 + j6 Ω
  Zan = Zab * Zac / suma; Zbn = Zab * Zbc / suma; Zcn = Zac * Zbc / suma;
  rama_b = Zbn + 5 - 2j; rama_c = Zcn + 10;
  Z = Zan + rama_b * rama_c / (rama_b + rama_c);
  imprimir_fasor('Zan', Zan, ' Ω');
  imprimir_fasor('Zbn', Zbn, ' Ω');
  imprimir_fasor('Zcn', Zcn, ' Ω');
  imprimir_fasor('Z', Z, ' Ω');
  imprimir_fasor('I', 30 / Z, ' A');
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
