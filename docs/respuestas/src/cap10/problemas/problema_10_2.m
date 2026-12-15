function problema_10_2()
  % Problema 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2): divisor con una rama capacitiva y una inductiva.
  % LCK en el nodo o.
  Vo = (4/2) / (1/2 + 1/(-5i) + 1/(4i));     % nodo o: (4 - Vo)/2 = Vo/(-j5) + Vo/(j4)
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
