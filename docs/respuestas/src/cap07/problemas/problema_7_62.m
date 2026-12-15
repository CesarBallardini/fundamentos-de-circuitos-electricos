function problema_7_62()
  % Problema 7.62 (Alexander y Sadiku, 3.ª ed., sección 7.6): un inductor alimentado desde los dos lados.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  tau = 2 / par([3, 6]);
  i_inf1 = 1 / 6;
  i1 = i_inf1 * (1 - exp(-1 / tau));
  i_inf2 = 1 / 6 + 1 / 3;
  printf('τ = %.6g s\n', tau);
  printf('i(t), 0 < t < 1 = %s A\n', sprintf('$%.4g - %.4ge^{-t}$', i_inf1, i_inf1));
  printf('i(1) = %.6g A\n', i1);
  printf('i(t), t > 1 = %s A\n', sprintf('$%.4g - %.4ge^{-(t-1)}$', i_inf2, i_inf2 - i1));
end
