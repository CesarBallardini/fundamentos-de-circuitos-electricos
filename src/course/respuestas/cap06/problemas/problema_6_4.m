function problema_6_4()
  % Problema 6.4 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión de un capacitor con corriente senoidal.
  % i = 6 sen 4t A en 2 F con v(0) = 1 V: v = 1 + (1/C) int_0^t i = 1.75 - 0.75 cos 4t V.
  C = 2;            % F
  a = 6 / 4 / C;    % (1/C) int 6 sen 4t = a(1 - cos 4t)
  printf('v(t) = %s V\n', sprintf('$%g-%g\\cos 4t$', 1 + a, a));
end
