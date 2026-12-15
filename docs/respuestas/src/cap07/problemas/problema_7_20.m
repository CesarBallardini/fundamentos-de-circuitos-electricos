function problema_7_20()
  % Problema 7.20 (Alexander y Sadiku, 3.ª ed., sección 7.3): L, R y energía a partir de la respuesta natural.
  R = 120 / 30;
  tau = 1 / 50;
  L = R * tau;
  printf('a) L = %.6g H\n', L);
  printf('a) R = %.6g Ω\n', R);
  printf('b) τ = %.6g ms\n', tau * 1e3);
  printf('c) w(0) = %.6g J\n', 0.5 * L * 30^2);
  printf('d) fracción en 10 ms = %.6g\n', 1 - exp(-2 * 10e-3 / tau));
end
