function problema_10_14()
  % Problema 10.14 (Alexander y Sadiku, 3.ª ed., sección 10.2): matriz de admitancias de dos nodos.
  % Matriz de admitancias de 2 x 2.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  Is = pol(20, 30);
  A = [1/(4i) + 1/(-2i) + 1/10,  -1/(4i);     % nodo 1
       -1/(4i),                  1/(4i) + 1/(2i) + 1/(-5i)];   % nodo 2
  x = A \ [-Is; Is];
  V1 = x(1);
  V2 = x(2);
  printf('V1 = %.6g%+.6gj V\n', partes(V1));
  printf('V2 = %.6g%+.6gj V\n', partes(V2));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
