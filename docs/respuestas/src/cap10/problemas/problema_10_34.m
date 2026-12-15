function problema_10_34()
  % Problema 10.34 (Alexander y Sadiku, 3.ª ed., sección 10.3): el circuito del ejemplo 10.10 por mallas.
  % Mallas: incógnitas [I1; I2; I3], con la supermalla 2-3; Io = I3.
  Za = 8 - 2i; Zb = 10 + 4i; Zc = 20 + 15i;
  A = [Za + Zb,     -Za,     -Zb;             % malla 1
       -(Za + Zb),  5 + Za,  Zb + Zc;         % supermalla 2-3
       0,           -1,      1];              % I3 - I2 = 3
  x = A \ [40i; 0; 3];
  Io = x(3);
  printf('Io = %.6g%+.6gi A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
