function problema_7_58()
  % Problema 7.58 (Alexander y Sadiku, 3.ª ed., sección 7.6): el circuito del problema 7.17 con una fuente de 20 V.
  i0 = 10; i_inf = 20 / (1 + 3);
  tau = 0.25 / (1 + 3);
  vo0 = 20 - 1 * i0; vo_inf = 20 - 1 * i_inf;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('vo(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', vo_inf, vo_inf - vo0, k));
  printf('i(t) = %s A\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', i_inf, i0 - i_inf, k));
end
