function propio_9_7()
  % Ejemplo propio 9.7 (apuntes del capítulo 9, sección 9.8): el transformador desfasador como rotación de fasores.
  % Datos supuestos: barra A ideal de 107.78∠0° kV; dos líneas a B, Z1 = 9.6 + j32 Ω (80 km, límite 550 A de pico)
  % y Z2 = 14.4 + j48 Ω (120 km), con un desfasador ideal al comienzo de la línea 2; consumo IL = 1000∠−10° A en B.
  % I1 = Z2/(Z1 + Z2)·IL − Icirc e I2 = Z1/(Z1 + Z2)·IL + Icirc, con Icirc = VA(e^(jα) − 1)/(Z1 + Z2);
  % VB = VA − Z1·I1. Los ángulos con |I1| = 550 A y con |I1| = |I2| se hallan por bisección.
  %
  % Resultado de los apuntes: con α = 0, 600 A y 400 A; con α = 4°, Icirc = 90.07∠18.70° A, I1 = 522.8∠−14.75° A,
  % I2 = 481.0∠−4.84° A, VB = 99.79∠−8.59° kV; límite en α = 2.55°; reparto igual en α = 5.09° (503.1 A).
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  Z1 = 9.6 + 32j; Z2 = 14.4 + 48j;
  IL = fasor(1000, -10);
  VA = sqrt(2) * 132e3 / sqrt(3);
  % I1 e I2 con el desfasador en a grados: [I1, I2]
  corrientes = @(a) [Z2, Z1] / (Z1 + Z2) * IL + [-1, 1] * VA * (exp(1j * a * pi / 180) - 1) / (Z1 + Z2);
  c0 = corrientes(0);
  c4 = corrientes(4);
  limite = fzero(@(a) abs(corrientes(a)(1)) - 550, [0, 10]);
  igual = fzero(@(a) abs(corrientes(a)(1)) - abs(corrientes(a)(2)), [0, 10]);
  imprimir_fasor('I1 con α = 0', c0(1), ' A');
  imprimir_fasor('I2 con α = 0', c0(2), ' A');
  imprimir_fasor('VB con α = 0', (VA - Z1 * c0(1)) / 1e3, ' kV');
  imprimir_fasor('Icirc con α = 4°', VA * (exp(1j * 4 * pi / 180) - 1) / (Z1 + Z2), ' A');
  imprimir_fasor('I1', c4(1), ' A');
  imprimir_fasor('I2', c4(2), ' A');
  imprimir_fasor('VB', (VA - Z1 * c4(1)) / 1e3, ' kV');
  c2 = corrientes(2); cm2 = corrientes(-2); ci = corrientes(igual);
  printf('|I1| con α = 2° = %.6g A\n', abs(c2(1)));
  printf('|I1| con α = −2° = %.6g A\n', abs(cm2(1)));
  printf('α para 550 A = %.6g °\n', limite);
  printf('α con reparto igual = %.6g °\n', igual);
  printf('|I1| = |I2| con reparto igual = %.6g A\n', abs(ci(1)));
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
