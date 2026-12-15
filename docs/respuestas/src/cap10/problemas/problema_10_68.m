function problema_10_68()
  % Problema 10.68 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin con dos fuentes controladas.
  % Las dos partes se acoplan por las fuentes controladas; Zth con 1 A de prueba.
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  Vs = -6i;                                   % 6 sen 10t = 6 cos(10t - 90°)
  Zp = par(1/(1i*10/20), 1i*10*1);            % 1/20 F || 1 H: -j2.5 Ω
  Vth = Zp * Vs / (1 + Zp/3);                 % vo = Zp (Vs - vo/3)
  Zth = Zp / (1 + Zp/3);                      % vo = Zp (1 - vo/3)
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
