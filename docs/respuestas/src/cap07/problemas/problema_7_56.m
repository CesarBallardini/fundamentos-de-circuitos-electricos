function problema_7_56()
  % Problema 7.56 (Alexander y Sadiku, 3.ª ed., sección 7.6): inductor cuando se desconecta una fuente de corriente.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  vb = (2 + 20 / 5) / (1 / 12 + 1 / 20 + 1 / 6 + 1 / 5);
  i0 = vb / 6;
  VTh = 20 * 20 / 25; RTh = par([20, 5]);
  i_inf = VTh / (RTh + 6);
  tau = 0.5 / (RTh + 6);
  v0 = 0.5 * (i_inf - i0) / tau;   % L di/dt en 0+
  printf('i(0) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', 0);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, 1 / tau));
end
