function propio_10_1()
  % Ejemplo propio 10.1: la red de tres barras como Ybus·V = I (datos supuestos; 132 kV, 50 Hz, por fase, pico).
  % Resultado de los apuntes: V1 = 110.02∠1.50° kV, V2 = 106.27∠−2.84° kV, V3 = 107.94∠−0.56° kV,
  % I12 = 269.54∠−8.51° A, I13 = 88.30∠−10.75° A, I23 = 219.67∠173.66° A.
  [Y, I] = red(1, 1, '');
  V = Y \ I;
  I12 = (V(1) - V(2)) / (9.6 + 32i);
  I13 = (V(1) - V(3)) / (14.4 + 48i);
  I23 = (V(2) - V(3)) / (6 + 20i);
  IC = V(2) / (200 + 60i);
  IB = 1e-3i * V(2);
  printf('Y11 = %.6g%+.6gj mS\n', partes(Y(1, 1) * 1e3));
  printf('Y12 = %.6g%+.6gj mS\n', partes(Y(1, 2) * 1e3));
  printf('Y22 = %.6g%+.6gj mS\n', partes(Y(2, 2) * 1e3));
  printf('Y33 = %.6g%+.6gj mS\n', partes(Y(3, 3) * 1e3));
  for k = 1:3
    printf('V%d = %.6g%+.6gj kV\n', k, partes(V(k) / 1e3));
  end
  printf('I12 = %.6g%+.6gj A\n', partes(I12));
  printf('I13 = %.6g%+.6gj A\n', partes(I13));
  printf('I23 = %.6g%+.6gj A\n', partes(I23));
  printf('IG = %.6g%+.6gj A\n', partes((112e3 * exp(6i * pi / 180) - V(1)) / 25i));
  printf('IR = %.6g%+.6gj A\n', partes((108e3 - V(3)) / 8i));
  printf('IC = %.6g%+.6gj A\n', partes(IC));
  printf('IB = %.6g%+.6gj A\n', partes(IB));
end

function [Y, I] = red(h, banco, sin_linea)
  % Ybus de la red de tres barras en el orden armónico h y las inyecciones de Norton de las dos fuentes.
  % Datos supuestos: líneas 9.6 + j32, 14.4 + j48 y 6 + j20 Ω; EG = 112∠6° kV detrás de j25 Ω (barra 1);
  % ER = 108∠0° kV detrás de j8 Ω (barra 3); carga 200 + j60 Ω y banco de j1 mS en la barra 2.
  z = @(zz) real(zz) + 1i * imag(zz) * h;
  y12 = 1 / z(9.6 + 32i); y13 = 1 / z(14.4 + 48i); y23 = 1 / z(6 + 20i);
  if strcmp(sin_linea, '1-3'), y13 = 0; end
  if strcmp(sin_linea, '2-3'), y23 = 0; end
  yg = 1 / (25i * h); yr = 1 / (8i * h); yc = 1 / z(200 + 60i);
  yb = banco * 1e-3i * h;
  Y = [y12 + y13 + yg,  -y12,                 -y13;
       -y12,            y12 + y23 + yc + yb,  -y23;
       -y13,            -y23,                 y13 + y23 + yr];
  I = [112e3 * exp(6i * pi / 180) / 25i; 0; 108e3 / 8i];
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
