function problema_10_6()
  % Problema 10.6 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente de tensión controlada por tensión.
  % VB en función de Vx y LCK en el nodo B.
  kB = 1 + 10i/20;                            % VB = kB Vx
  Vx = -3 / ((4 - kB)/20 - 1/20);             % nodo B: (4Vx - kB Vx)/20 + 3 = Vx/20
  printf('Vx = %.6g%+.6gi V\n', partes(Vx));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
