function problema_7_66()
  % Problema 7.66 (Alexander y Sadiku, 3.ª ed., sección 7.7): integrador con pérdidas.
  vo_inf = -50e3 / 20e3 * 1;
  tau = 50e3 * 0.5e-6;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', 0);
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('vo(t) = %s V\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', vo_inf, -vo_inf, 1 / tau));
end
