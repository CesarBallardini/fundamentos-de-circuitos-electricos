function problema_7_22()
  % Problema 7.22 (Alexander y Sadiku, 3.ª ed., sección 7.3): descarga de un inductor con su resistencia en serie.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  i0 = 10;
  tau = 2 / (1 + par([5, 20]));
  v0 = -par([5, 20]) * i0;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', 0);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, k));
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, k));
end
