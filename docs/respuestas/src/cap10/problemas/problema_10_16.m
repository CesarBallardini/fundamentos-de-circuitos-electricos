function problema_10_16()
  % Problema 10.16 (Alexander y Sadiku, 3.ª ed., sección 10.2): tensión de un inductor entre dos nodos.
  % Matriz de admitancias de 2 x 2; Vx = VA - VB.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  I2 = pol(3, 45);
  A = [1/5 + 1/(4i),  -1/(4i);                % nodo A
       -1/(4i),       1/(4i) + 1/(-3i)];      % nodo B
  x = A \ [2; I2];
  Vx = x(1) - x(2);
  printf('Vx = %.6g%+.6gj V\n', partes(Vx));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
