function propio_10_4()
  % Ejemplo propio 10.4: el generador de la red de tres barras como fuente de corriente (datos supuestos).
  % Resultado de los apuntes: IN = 4480∠−84° A, IG = 357.79∠−9.06° A en las dos formas, 4400.6 A por la
  % reactancia en la forma de Norton, 4.8 y 726.2 Mvar, 58.04 + j10.82 MVA en los bornes.
  [Y, I] = red(1, 1, '');
  V = Y \ I;
  EG = 112e3 * exp(6i * pi / 180);
  IN = EG / 25i;
  IGt = (EG - V(1)) / 25i;
  IX = V(1) / 25i;
  for k = 1:3
    printf('V%d = %.6g%+.6gj kV\n', k, partes(V(k) / 1e3));
  end
  printf('IN = %.6g%+.6gj A\n', partes(IN));
  printf('IG en la forma de Thevenin = %.6g%+.6gj A\n', partes(IGt));
  printf('IG en la forma de Norton = %.6g%+.6gj A\n', partes(IN - IX));
  printf('I por la reactancia en la forma de Norton = %.6g%+.6gj A\n', partes(IX));
  printf('Q de la reactancia en la forma serie = %.6g Mvar\n', 3 * 0.5 * 25 * abs(IGt)^2 / 1e6);
  printf('Q de la reactancia en la forma paralelo = %.6g Mvar\n', 3 * 0.5 * 25 * abs(IX)^2 / 1e6);
  printf('S en los bornes = %.6g%+.6gj MVA\n', partes(3 * 0.5 * V(1) * conj(IGt) / 1e6));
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
