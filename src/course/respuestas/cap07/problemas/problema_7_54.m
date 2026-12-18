function problema_7_54()
  % Problema 7.54 (Alexander y Sadiku, 3.ª ed., sección 7.6): otros dos circuitos RL con una llave que se cierra.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  ia0 = 2 * 4 / (4 + 4);
  ia_inf = 2 * par([4, 12]) / (par([4, 12]) + 4);
  tau_a = 3.5 / (4 + par([4, 12]));
  ib0 = 10 / (2 + 3);
  VTh = (10 / 2 + 24 / 6) / (1 / 2 + 1 / 6);   % Millman
  ib_inf = VTh / (par([2, 6]) + 3);
  tau_b = 2 / (par([2, 6]) + 3);
  printf('a) i, t < 0 = %.6g A\n', ia0);
  printf('a) τ = %.6g s\n', tau_a);
  printf('a) i(t), t > 0 = %s A\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', ia_inf, ia0 - ia_inf, 1 / tau_a));
  printf('b) i, t < 0 = %.6g A\n', ib0);
  printf('b) τ = %.6g s\n', tau_b);
  printf('b) i(t), t > 0 = %s A\n', strrep(sprintf('$%.4g - %.4ge^{-%.4gt}$', ib_inf, ib_inf - ib0, 1 / tau_b), ' 1e', ' e'));
end
