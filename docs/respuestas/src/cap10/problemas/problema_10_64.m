function problema_10_64()
  % Problema 10.64 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalente de Norton entre dos nodos.
  % ZN con la fuente abierta; Vth por división de corriente; IN = Vth/ZN.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Is = pol(3, 60);
  Z1 = 60 + 80i; Z2 = 40 - 30i;               % las dos ramas
  I1 = Is * Z2 / (Z1 + Z2);                   % división de corriente
  I2 = Is * Z1 / (Z1 + Z2);
  Vth = 80i*I1 - (-30i)*I2;
  ZN = par(100, 50i);
  printf('ZN = %.6g%+.6gi Ω\n', partes(ZN));
  printf('IN = %.6g%+.6gi A\n', partes(Vth / ZN));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
