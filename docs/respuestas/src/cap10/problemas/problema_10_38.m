function problema_10_38()
  % Problema 10.38 (Alexander y Sadiku, 3.ª ed., sección 10.3): mallas, supermalla y fuente de tensión flotante.
  % Mallas: I1 = 2 A; incógnitas [I2; I3; I4]; Io = -I2.
  I1 = 2;                                     % la fuente de 2 A fija la malla 1
  Vs = 10i;                                   % 10∠90° V
  A = [2 - 4i,  0,       4i;                  % malla 2
       4i,      1 + 2i,  1 - 4i;              % supermalla 3-4
       0,       -1,      1];                  % I4 - I3 = 4
  x = A \ [2*I1 - Vs; 2i*I1; 4];
  Io = -x(1);
  printf('Io = %.6g%+.6gj A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
