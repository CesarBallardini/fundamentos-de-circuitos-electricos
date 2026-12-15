function problema_10_36()
  % Problema 10.36 (Alexander y Sadiku, 3.ª ed., sección 10.3): mallas con dos fuentes de corriente.
  % I1 = j4 A e I3 = -2 A; la malla 2 da I2.
  I1 = 4i; I3 = -2;                           % las fuentes de corriente fijan las mallas 1 y 3
  I2 = (2*I1 + 2*I3 - 12) / (4 - 3i);         % malla 2
  Vo = 2 * (I1 - I2);
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
