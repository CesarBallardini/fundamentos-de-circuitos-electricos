function problema_10_11()
  % Problema 10.11 (Alexander y Sadiku, 3.ª ed., sección 10.2): dos nodos y una fuente controlada por corriente.
  % Incógnitas [VB; VC; Io].
  A = [1/2 + 1/2,  -1/2,          -2;         % nodo B (entra 2 Io)
       -1/2,       1/2 + 1/(8i),  -1;         % nodo C (entra Io)
       0,          1/(-5i),        1];        % Io = (4 - VC)/(-j5)
  b = [4/2; 0; 4/(-5i)];
  x = A \ b;
  Io = x(3);
  printf('Io = %.6g%+.6gj A\n', partes(Io));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
