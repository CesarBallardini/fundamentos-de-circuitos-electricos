function problema_7_11()
  % Problema 7.11 (Alexander y Sadiku, 3.ª ed., sección 7.3): descarga de un inductor con dos resistores.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  va = 24 * par([4, 8]) / (3 + par([4, 8]));
  io0 = va / 8;
  tau = 4 / (4 + 8);
  printf('τ = %.6g s\n', tau);
  printf('io(0+) = %.6g A\n', io0);
  printf('io(∞) = %.6g A\n', 0);
  printf('io(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', io0, 1 / tau));
end
