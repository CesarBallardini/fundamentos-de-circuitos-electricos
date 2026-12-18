function problema_7_59()
  % Problema 7.59 (Alexander y Sadiku, 3.ª ed., sección 7.6): tensión de un inductor con una fuente escalón.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  VTh = 18 * 3 / (6 + 3); RTh = par([6, 3]);
  i_inf = VTh / (RTh + 4);
  tau = 1.5 / (RTh + 4);
  vo0 = 1.5 * i_inf / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, 1 / tau));
end
