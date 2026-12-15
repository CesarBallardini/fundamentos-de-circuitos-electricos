function problema_7_83()
  % Problema 7.83 (Alexander y Sadiku, 3.ª ed., sección 7.9): un circuito RC que mide la velocidad de un caballo.
  tau = 34e6 * 15e-6;
  t = tau * log(120 / (120 - 85.6));
  printf('τ = %.6g s\n', tau);
  printf('t = %.6g s\n', t);
  printf('velocidad = %.6g m/s\n', 4000 / t);
  printf('velocidad = %.6g km/h\n', 4000 / t * 3.6);
end
