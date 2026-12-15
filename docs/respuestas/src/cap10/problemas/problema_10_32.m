function problema_10_32()
  % Problema 10.32 (Alexander y Sadiku, 3.ª ed., sección 10.3): fuente de tensión controlada por tensión.
  % VB = -3 Vo y LCK en el nodo A.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Is = pol(4, -30);
  Vo = Is / (1/2 + (1 + 3)/(4i));             % nodo A, con VB = -3 Vo
  Io = -3 * Vo / (-2i);
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
  printf('Io = %.6g%+.6gi A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
