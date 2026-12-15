function problema_7_67()
  % Problema 7.67 (Alexander y Sadiku, 3.ª ed., sección 7.7): seguidor de tensión con una red RC.
  R = 10e3; C = 1e-6; v0 = 5;
  tau = 3 * R * C;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', v0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, 1 / tau));
end
