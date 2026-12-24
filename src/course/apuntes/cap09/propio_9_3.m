function propio_9_3()
  % Ejemplo propio 9.3 (apuntes del capítulo 9, sección 9.5): la impedancia serie de una línea de 132 kV.
  % Datos supuestos: línea de 80 km con 0.12 Ω/km y 0.40 Ω/km a 50 Hz entre las barras del ejemplo propio 9.1,
  % VA = 107.78∠0° kV y VB = 105.2∠−12° kV. Z = 80·(0.12 + j0.40) Ω, L = X/ω, Y = 1/Z = G + jB,
  % I = (VA − VB)/Z, VR = R·I y VX = jX·I.
  %
  % Resultado de los apuntes: Z = 9.6 + j32 Ω = 33.41∠73.30° Ω, 1.273 mH/km, G = 8.601 mS, B = −28.67 mS,
  % I = 670.8∠4.13° A, VR = 6.44∠4.13° kV, VX = 21.46∠94.13° kV.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 2 * pi * 50;
  Z = (0.12 + 0.40j) * 80;
  Y = 1 / Z;
  VA = fasor(sqrt(2) * 132e3 / sqrt(3), 0);
  VB = fasor(105.2e3, -12);
  I = (VA - VB) / Z;
  imprimir_fasor('Z', Z, ' Ω');
  printf('L por km = %.6g mH/km\n', 0.40 / omega * 1e3);
  printf('L total = %.6g mH\n', imag(Z) / omega * 1e3);
  printf('X/R = %.6g\n', imag(Z) / real(Z));
  printf('G = %.6g mS\n', real(Y) * 1e3);
  printf('B = %.6g mS\n', imag(Y) * 1e3);
  imprimir_fasor('I', I, ' A');
  imprimir_fasor('VR', real(Z) * I / 1e3, ' kV');
  imprimir_fasor('VX', 1j * imag(Z) * I / 1e3, ' kV');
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
