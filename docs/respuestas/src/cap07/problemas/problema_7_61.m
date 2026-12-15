function problema_7_61()
  % Problema 7.61 (Alexander y Sadiku, 3.ª ed., sección 7.6): una fuente de corriente que cambia de valor.
  i0 = 5; i_inf = 10;
  tau = 0.5 / 4;
  v0 = 0.5 * (i_inf - i0) / tau;   % L di/dt en 0+
  k = 1 / tau;
  printf('i, t < 0 = %.6g A\n', i0);
  printf('v, t < 0 = %.6g V\n', 0);
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('i(t) = %s A\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', i_inf, i_inf - i0, k));
  printf('v(t), t > 0 = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, k));
end
