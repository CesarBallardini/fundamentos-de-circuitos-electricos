function propio_10_7()
  % Ejemplo propio 10.7: el equivalente de Thevenin de una barra y su nivel de cortocircuito (datos supuestos).
  % Resultado de los apuntes: Zth = 5.1157 + j17.8007 Ω, Icc = 1309.23 − j5586.58 A (4057.3 A eficaces),
  % Scc = 927.6 MVA, V2' = 103.716∠−4.931° kV; sin la línea 1-3, 4035.3 A y 922.6 MVA; sin la 2-3, 1551.7 A y
  % 354.8 MVA.
  [Vth, Zth] = thevenin('');
  Icc = Vth / Zth;
  Zn = 400 + 120i;
  V2n = Vth * Zn / (Zn + Zth);
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj kV\n', partes(Vth / 1e3));
  printf('Icc = %.6g%+.6gj A\n', partes(Icc));
  printf('Icc eficaz = %.6g A\n', abs(Icc) / sqrt(2));
  printf('Scc = %.6g MVA\n', sqrt(3) * 132e3 * abs(Icc) / sqrt(2) / 1e6);
  printf('V2 con la carga nueva = %.6g%+.6gj kV\n', partes(V2n / 1e3));
  printf('I de la carga nueva = %.6g%+.6gj A\n', partes(V2n / Zn));
  lineas = {'1-3', '2-3'};
  for k = 1:2
    [Vth, Zth] = thevenin(lineas{k});
    Icc = Vth / Zth;
    printf('Zth sin la línea %s = %.6g%+.6gj Ω\n', lineas{k}, partes(Zth));
    printf('Vth sin la línea %s = %.6g%+.6gj kV\n', lineas{k}, partes(Vth / 1e3));
    printf('Icc sin la línea %s = %.6g%+.6gj A\n', lineas{k}, partes(Icc));
    printf('Icc eficaz sin la línea %s = %.6g A\n', lineas{k}, abs(Icc) / sqrt(2));
    printf('Scc sin la línea %s = %.6g MVA\n', lineas{k}, sqrt(3) * 132e3 * abs(Icc) / sqrt(2) / 1e6);
  end
end

function [Vth, Zth] = thevenin(sin_linea)
  % Vth (la tensión de operación) y Zth (elemento 2,2 de Zbus) de la barra 2.
  [Y, I] = red(1, 1, sin_linea);
  V = Y \ I;
  Z = inv(Y);
  Vth = V(2);
  Zth = Z(2, 2);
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
