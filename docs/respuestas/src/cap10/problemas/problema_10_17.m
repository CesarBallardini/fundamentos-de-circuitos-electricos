function problema_10_17()
  % Problema 10.17 (Alexander y Sadiku, 3.ª ed., sección 10.2): un puente de impedancias.
  % Incógnitas [VB; VC]; Io = (VB - VC)/2.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Vs = pol(100, 20);
  A = [1/(4i) + 1/3 + 1/2,  -1/2;             % nodo B
       -1/2,                1/1 + 1/(-2i) + 1/2];   % nodo C
  x = A \ [Vs/(4i); Vs/1];
  Io = (x(1) - x(2)) / 2;
  printf('Io = %.6g%+.6gi A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
