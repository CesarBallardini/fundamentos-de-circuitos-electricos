function problema_6_39()
  % Problema 6.39 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente de un inductor a partir de su tensión.
  % v = 3t^2 + 2t + 4 V en 200 mH con i(0) = 1 A: i = 1 + (1/L) int_0^t v.
  L = 0.2;                                     % H
  c3 = 3 / 3 / L; c2 = 2 / 2 / L; c1 = 4 / L;  % coeficientes de t^3, t^2 y t
  printf('i(t) = %s A\n', sprintf('$%gt^3+%gt^2+%gt+1$', c3, c2, c1));
end
