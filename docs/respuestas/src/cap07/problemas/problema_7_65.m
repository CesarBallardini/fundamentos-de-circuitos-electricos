function problema_7_65()
  % Problema 7.65 (Alexander y Sadiku, 3.ª ed., sección 7.6): un pulso de tensión que carga y descarga un inductor.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  VTh = 10 * 20 / 25; RTh = par([5, 20]);
  tau = 2 / RTh;
  i_inf = VTh / RTh;
  i1 = i_inf * (1 - exp(-1 / tau));
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('i(t), 0 < t < 1 = %s A\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', i_inf, i_inf, k));
  printf('i(1) = %.6g A\n', i1);
  printf('i(t), t > 1 = %s A\n', sprintf('$%.4ge^{-%.4g(t-1)}$', i1, k));
end
