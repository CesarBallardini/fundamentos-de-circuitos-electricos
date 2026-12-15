function problema_10_56()
  % Problema 10.56 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin y de Norton de otras dos redes.
  % Zth con las fuentes anuladas, Vth por divisores; IN = Vth/Zth.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Zth_a = 6 + par(4i, -2i);
  Vth_a = 2 * Zth_a;
  V_izq = pol(120, 45) * 60 / (30 + 60);      % Thevenin de la fuente con 30 y 60 Ω
  Z_izq = par(30, 60);
  Vth_b = V_izq * (-5i) / (Z_izq + 10i - 5i);
  Zth_b = par(-5i, 10i + Z_izq);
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
