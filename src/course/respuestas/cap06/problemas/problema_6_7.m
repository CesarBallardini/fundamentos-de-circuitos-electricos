function problema_6_7()
  % Problema 6.7 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión de un capacitor con corriente en rampa.
  % i = 4t mA en 50 mF con v(0) = 10 V: v = 10 + (1/C) int_0^t i = 10 + 0.04 t^2 V.
  C = 50e-3;           % F
  a = 4e-3 / 2 / C;    % V/s^2, coeficiente de t^2
  printf('v(t) = %s V\n', sprintf('$%g+%gt^2$', 10, a));
end
