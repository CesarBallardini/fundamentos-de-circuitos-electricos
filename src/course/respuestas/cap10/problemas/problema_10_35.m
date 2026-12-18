function problema_10_35()
  % Problema 10.35 (Alexander y Sadiku, 3.ª ed., sección 10.3): el problema de práctica 10.10 por mallas.
  % Mallas: incógnitas [I1; I2; I3], con la supermalla; Io = I3.
  Za = 4 + 2i; Zb = 1 - 3i; Zd = 10 - 5i;
  A = [Za + Zb + 8,  -8,  -Zb;                % malla superior
       -(8 + Zb),    8,   Zb + Zd;            % supermalla
       0,            -1,  1];                 % I3 - I2 = 4∠-90°
  x = A \ [0; 20; -4i];
  Io = x(3);
  printf('Io = %.6g%+.6gj A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
