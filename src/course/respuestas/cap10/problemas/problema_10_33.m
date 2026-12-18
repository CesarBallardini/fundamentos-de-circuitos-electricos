function problema_10_33()
  % Problema 10.33 (Alexander y Sadiku, 3.ª ed., sección 10.3): el circuito del problema 10.15 por mallas.
  % Mallas en sentido horario: incógnitas [I1; I3; I4], con I2 = 5 A.
  I2 = 5;                                     % la fuente de corriente fija la malla 2
  A = [2 - 2i,  2i,        0;                 % malla 1
       2i,      -2i + 1i,  4;                 % supermalla 3-4
       -2,      1,         1];                % I4 - I3 = 2(I1 - I3)
  x = A \ [-20i; 1i*I2; 0];
  I = x(1) - x(2);
  printf('I = %.6g%+.6gj A\n', partes(I));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
