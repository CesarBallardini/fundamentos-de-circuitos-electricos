function problema_7_60()
  % Problema 7.60 (Alexander y Sadiku, 3.ª ed., sección 7.6): tensión de un inductor con una fuente de corriente.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  tau = 8 / par([5, 20]);
  v0 = 8 * 4 / tau;
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', 0);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-t/%.4g}$', v0, tau));
end
