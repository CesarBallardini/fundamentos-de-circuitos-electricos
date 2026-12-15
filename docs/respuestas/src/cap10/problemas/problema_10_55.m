function problema_10_55()
  % Problema 10.55 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin y de Norton de dos redes.
  % Divisores para Vth; Zth con las fuentes anuladas; IN = Vth/Zth.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Vth_a = pol(50, 30) * (-10i) / (20i - 10i);
  Zth_a = 10 + par(20i, -10i);
  Vth_b = 4 * 8 * 10i / (8 - 5i + 10i);
  Zth_b = par(8 - 5i, 10i);
  printf('a) Zth = %.6g%+.6gi Ω\n', partes(Zth_a));
  printf('a) Vth = %.6g%+.6gi V\n', partes(Vth_a));
  printf('a) IN = %.6g%+.6gi A\n', partes(Vth_a / Zth_a));
  printf('b) Zth = %.6g%+.6gi Ω\n', partes(Zth_b));
  printf('b) Vth = %.6g%+.6gi V\n', partes(Vth_b));
  printf('b) IN = %.6g%+.6gi A\n', partes(Vth_b / Zth_b));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
