function problema_6_12()
  % Problema 6.12 (Alexander y Sadiku, 3.ª ed., sección 6.2): potencia de un capacitor en paralelo con un resistor.
  % v = 6 exp(-2000t) V sobre 100 mF || 12 Ohm: p = v (C dv/dt + v/R) = 36(-2000 C + 1/R) exp(-4000t).
  C = 100e-3; R = 12;                      % F, Ohm
  coeficiente = 36 * (C * -2000 + 1 / R);  % W
  printf('p(t) = %s W\n', sprintf('$%.4ge^{-4000t}$', coeficiente));
end
