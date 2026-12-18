function problema_13_1()
  % Problema 13.1 (Alexander y Sadiku, 3.ª ed., sección 13.2): tres bobinas acopladas en serie.
  % L = suma de L + 2 suma de (+-M): la mutua suma si la corriente entra por los dos puntos del par.
  s = [1 -1 1];   % +1 si la corriente entra por el punto: 6 H, 8 H, 10 H
  L = 6 + 8 + 10 + 2 * (s(1) * s(2) * 4 + s(2) * s(3) * 5 + s(1) * s(3) * 2);   % H
  printf('L = %.6g H\n', L);
end
