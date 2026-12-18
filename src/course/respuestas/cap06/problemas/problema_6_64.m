function problema_6_64()
  % Problema 6.64 (Alexander y Sadiku, 3.ª ed., sección 6.5): un inductor que cambia de red.
  % Figura 6.86: i = -6 A en cd (posición A); v(0+) = 12 - 4 i(0); en cd v = 0.
  i0 = -6;   % A
  printf('a) i = %.6g A\n', i0);
  printf('b) v(0⁺) = %.6g V\n', 12 - 4 * i0);
  printf('c) v(∞) = %.6g V\n', 0);
end
