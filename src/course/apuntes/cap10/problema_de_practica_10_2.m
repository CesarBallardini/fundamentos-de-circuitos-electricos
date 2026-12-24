function problema_de_practica_10_2()
  % Problema de práctica 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2, p. 417): un supernodo.
  % Figura 10.6: supernodo de los nodos 1 y 2, unidos por la fuente de 20∠60° V (+ del lado del nodo 1).
  % Respuesta del libro: V1 = 19.36∠69.67° V, V2 = 3.376∠165.7° V.
  E = 20 * exp(1i * 60 * pi / 180);
  A = [1/4 + 1/(4i),  1/(-1i) + 1/2;   % supernodo
       1,             -1];             % fuente: V1 - V2 = E
  x = A \ [15/4; E];
  printf('V1 = %.6g%+.6gj V\n', partes(x(1)));
  printf('V2 = %.6g%+.6gj V\n', partes(x(2)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
