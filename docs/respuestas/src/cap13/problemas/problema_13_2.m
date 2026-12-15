function problema_13_2()
  % Problema 13.2 (Alexander y Sadiku, 3.ª ed., sección 13.2): otras tres bobinas acopladas en serie.
  % L = suma de L + 2 suma de (+-M): la mutua suma si la corriente entra por los dos puntos del par.
  s = [1 1 -1];   % +1 si la corriente entra por el punto: 10 H, 12 H, 8 H
  L = 10 + 12 + 8 + 2 * (s(1) * s(2) * 6 + s(2) * s(3) * 6 + s(1) * s(3) * 4);   % H
  printf('L = %.6g H\n', L);
end
