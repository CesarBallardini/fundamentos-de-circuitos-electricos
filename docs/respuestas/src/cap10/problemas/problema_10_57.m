function problema_10_57()
  % Problema 10.57 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin y de Norton.
  % Zth con la fuente en corto, Vth por un divisor; IN = Vth/Zth.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Zth = 2 + par(5 - 10i, 20i);
  Vth = pol(60, 120) * 20i / (5 - 10i + 20i);
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('IN = %.6g%+.6gj A\n', partes(Vth / Zth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
