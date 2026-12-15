function problema_7_71()
  % Problema 7.71 (Alexander y Sadiku, 3.ª ed., sección 7.7): un no inversor que carga un capacitor.
  v_inf = 3 * (1 + 10e3 / 10e3);
  tau = 20e3 * 10e-6;
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', 0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', v_inf, v_inf, 1 / tau));
end
