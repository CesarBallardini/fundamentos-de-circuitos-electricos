function problema_6_57()
  % Problema 6.57 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente con una fuente controlada.
  % Figura 6.79 con di/dt = 1 A/s: i3' + i5' = 1 y 3 i3' - 5 i5' = 2; Leq = 4 + 3 i3'.
  x = [1 1; 3 -5] \ [1; 2];   % i3' e i5' con di/dt = 1 A/s
  Leq = 4 + 3 * x(1);          % H
  printf('Leq = %.6g H\n', Leq);
end
