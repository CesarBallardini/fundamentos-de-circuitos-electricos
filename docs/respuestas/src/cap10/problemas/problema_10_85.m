function problema_10_85()
  % Problema 10.85 (Alexander y Sadiku, 3.ª ed., sección 10.8): cuatro nodos y una fuente controlada.
  % Incógnitas [VT; VA; VB; VC]; Vo = VT - VC.
  A = [1/2 + 1,  -1/2 + 0.25,  -0.25,                        -1;          % nodo T
       -1/2,     1/2 + 1,      -1,                           0;           % nodo A
       0,        -1 - 0.25,    1 + 1/(-1i) + 1/(1i) + 0.25,  -1/(-1i);    % nodo B
       -1,       0,            -1/(-1i),                     1/(-1i) + 1 + 1/2];   % nodo C
  x = A \ [0; 2; 0; 0];
  Vo = x(1) - x(4);
  printf('Vo = %.6g%+.6gj V\n', partes(Vo));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
