function problema_7_76()
  % Problema 7.76 (Alexander y Sadiku, 3.ª ed., sección 7.8): el problema 7.49 resuelto por simulación.
  tau = (4 + 6) * 0.5;
  v_inf = 2 * 4;
  v1 = v_inf * (1 - exp(-1 / tau));
  printf('τ = %.6g s\n', tau);
  printf('v(t), 0 < t < 1 = %s V\n', sprintf('$%.4g - %.4ge^{-t/%.4g}$', v_inf, v_inf, tau));
  printf('v(1) = %.6g V\n', v1);
  printf('v(t), t > 1 = %s V\n', sprintf('$%.4ge^{-(t-1)/%.4g}$', v1, tau));
end
