function problema_7_46()
  % Problema 7.46 (Alexander y Sadiku, 3.ª ed., sección 7.5): carga de un capacitor desde una fuente de corriente.
  v_inf = 5 * 6;
  tau = (6 + 2) * 0.25;
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', 0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-t/%.4g}$', v_inf, v_inf, tau));
end
