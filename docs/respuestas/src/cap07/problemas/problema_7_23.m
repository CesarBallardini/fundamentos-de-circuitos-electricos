function problema_7_23()
  % Problema 7.23 (Alexander y Sadiku, 3.ª ed., sección 7.3): respuesta natural de un RL con un divisor.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  vo0 = 2;
  tau = (1 / 3) / par([2, 3 + 1]);
  vx0 = vo0 * 1 / (3 + 1);
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, k));
  printf('vx(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vx0, k));
end
