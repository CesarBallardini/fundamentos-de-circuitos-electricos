function problema_10_15()
  % Problema 10.15 (Alexander y Sadiku, 3.ª ed., sección 10.2): dos fuentes independientes y una controlada.
  % Incógnitas [VA; VB]; I = VA/(-j2).
  Vs = -20i;                                  % 20∠-90° V
  A = [1/2 + 1/(-2i) + 1/(1i),  -1/(1i);      % nodo A
       -1/(1i) - 2/(-2i),       1/(1i) + 1/4];   % nodo B (entra 2I = 2 VA/(-j2))
  x = A \ [Vs/2 - 5; 5];
  I = x(1) / (-2i);
  printf('I = %.6g%+.6gj A\n', partes(I));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
