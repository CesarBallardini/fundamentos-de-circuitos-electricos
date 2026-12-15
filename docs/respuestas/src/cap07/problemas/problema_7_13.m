function problema_7_13()
  % Problema 7.13 (Alexander y Sadiku, 3.ª ed., sección 7.3): R, L y energía a partir de la respuesta natural.
  R = 20 / 4e-3;
  tau = 1e-3;
  w = 20 * 4e-3 * tau / 2 * (1 - exp(-2 * 0.5e-3 / tau));
  printf('a) R = %.6g kΩ\n', R / 1e3);
  printf('a) L = %.6g H\n', R * tau);
  printf('a) τ = %.6g ms\n', tau * 1e3);
  printf('b) w = %.6g µJ\n', w * 1e6);
end
