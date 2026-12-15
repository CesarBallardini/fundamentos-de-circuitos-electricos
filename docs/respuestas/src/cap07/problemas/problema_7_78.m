function problema_7_78()
  % Problema 7.78 (Alexander y Sadiku, 3.ª ed., sección 7.8): inductor que pasa a alimentarse por otro resistor.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  vn0 = 108 * par([6, 4]) / (6 + par([6, 4]));
  i0 = vn0 / 4;
  VTh = 108 * 6 / 9; RTh = par([3, 6]);
  i_inf = VTh / (RTh + 4);
  tau = 2 / (RTh + 4);
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('i(t) = %s A\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', i_inf, i_inf - i0, 1 / tau));
end
