function propio_10_3()
  % Ejemplo propio 10.3: aportes de dos fuentes y una armónica en la red de tres barras (datos supuestos).
  % Resultado de los apuntes: I12' = 938.92∠−73.587° A, I12'' = 860.79∠89.915° A, I12 con −3° = 314.33∠−7.52° A,
  % Z22(5ω) = 121.225∠76.20° Ω, V2(5) = 3030.6∠76.20° V (sin banco, 75.99∠81.40° Ω), pico en h = 8.28 con 1166.1 Ω.
  [Y, I] = red(1, 1, '');
  Vg = Y \ [I(1); 0; 0];
  Vr = Y \ [0; 0; I(3)];
  I12g = (Vg(1) - Vg(2)) / (9.6 + 32i);
  I12r = (Vr(1) - Vr(2)) / (9.6 + 32i);
  [hp, zp] = fminbnd(@(h) -abs(z22(h, 1, 1)), 7, 10, optimset('TolX', 1e-10));
  X_red = imag(z22(1, 0, 0));
  printf('I12 con el generador solo = %.6g%+.6gj A\n', partes(I12g));
  printf('I12 con la red externa sola = %.6g%+.6gj A\n', partes(I12r));
  printf('I12 = %.6g%+.6gj A\n', partes(I12g + I12r));
  printf('I12 con la red externa a −3° = %.6g%+.6gj A\n', partes(I12g + I12r * exp(-3i * pi / 180)));
  printf('Z22 a 250 Hz = %.6g%+.6gj Ω\n', partes(z22(5, 1, 1)));
  printf('V2 a 250 Hz = %.6g%+.6gj V\n', partes(25 * z22(5, 1, 1)));
  printf('Z22 a 250 Hz sin el banco = %.6g%+.6gj Ω\n', partes(z22(5, 0, 1)));
  printf('V2 a 250 Hz sin el banco = %.6g%+.6gj V\n', partes(25 * z22(5, 0, 1)));
  printf('h de la resonancia = %.6g\n', hp);
  printf('|Z22| en la resonancia = %.6g Ω\n', -zp);
  printf('X_red = %.6g Ω\n', X_red);
  printf('h estimado = %.6g\n', sqrt(1 / (X_red * 1e-3)));
end

function z = z22(h, banco, carga)
  % Impedancia vista desde la barra 2 en el orden armónico h, con o sin el banco y la carga.
  Y = red(h, banco, '');
  if ~carga
    Y(2, 2) = Y(2, 2) - 1 / (200 + 60i * h);
  end
  Z = inv(Y);
  z = Z(2, 2);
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
