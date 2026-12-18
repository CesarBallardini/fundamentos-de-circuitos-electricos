function problema_7_64()
  % Problema 7.64 (Alexander y Sadiku, 3.ª ed., sección 7.6): tensión en 3 Ω cuando una llave puentea 2 Ω.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  v_par = 10 * par([3, 2]) / (6 + par([3, 2]));
  i0 = v_par / 2;
  VTh = 10 * 3 / 9; RTh = par([6, 3]);
  i_inf = VTh / RTh;
  tau = 4 / RTh;
  vo0 = 4 * (i_inf - i0) / tau;   % L di/dt en 0+
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-t/%.4g}$', vo0, tau));
end
