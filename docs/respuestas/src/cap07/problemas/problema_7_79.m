function problema_7_79()
  % Problema 7.79 (Alexander y Sadiku, 3.ª ed., sección 7.8): inductor que pasa de 12 V a una fuente de 4 V invertida.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  io0 = 12 / 3;
  io_inf = -4 / (3 + 5);
  tau = 0.1 / par([3 + 5, 4]);
  printf('τ = %.6g s\n', tau);
  printf('io(0+) = %.6g A\n', io0);
  printf('io(∞) = %.6g A\n', io_inf);
  printf('io(t) = %s A\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', io_inf, io0 - io_inf, 1 / tau));
end
