function problema_10_84()
  % Problema 10.84 (Alexander y Sadiku, 3.ª ed., sección 10.8): fuente de corriente controlada por tensión.
  % Incógnitas [VT; VA; VB], con Vo = VT.
  A = [1/(-2i) + 1/2,  -1/(-2i),          2;            % nodo T (sale 2 VB)
       -1/(-2i),       1/(-2i) + 1/(4i),  -1/(4i);      % nodo A
       0,              -1/(4i),           1/(4i) + 1 - 2];   % nodo B (entra 2 VB)
  x = A \ [0; 3; 0];
  Vo = x(1);
  printf('Vo = %.6g%+.6gi V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
