function problema_10_67()
  % Problema 10.67 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin de un puente.
  % Dos divisores de tensión; Zth con la fuente en corto; IN = Vth/Zth.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Vs = pol(60, 45);
  Vth = Vs*10/(13 - 5i + 10) - Vs*(8 + 6i)/(12 + 8 + 6i);
  Zth = par(13 - 5i, 10) + par(12, 8 + 6i);
  printf('Zth = %.6g%+.6gi Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gi V\n', partes(Vth));
  printf('IN = %.6g%+.6gi A\n', partes(Vth / Zth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
