function problema_7_7()
  % Problema 7.7 (Alexander y Sadiku, 3.ª ed., sección 7.2): un divisor que cambia de carga.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  vo0 = 12 * 40e3 / (20e3 + 40e3);
  vo_inf = 12 * 30e3 / (20e3 + 30e3);
  tau = par([20e3, 30e3]) * 2e-3;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', vo_inf);
  printf('vo(t) = %s V\n', sprintf('$%.4g + %.4ge^{-t/%.4g}$', vo_inf, vo0 - vo_inf, tau));
end
