function problema_7_42()
  % Problema 7.42 (Alexander y Sadiku, 3.ª ed., sección 7.5): la misma llave, cerrándose o abriéndose.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  v_div = 12 * 4 / (2 + 4);
  tau_a = par([2, 4]) * 3;
  tau_b = 4 * 3;
  printf('a) τ = %.6g s\n', tau_a);
  printf('a) vo(t) = %s V\n', sprintf('$%.4g - %.4ge^{-t/%.4g}$', v_div, v_div, tau_a));
  printf('b) τ = %.6g s\n', tau_b);
  printf('b) vo(t) = %s V\n', sprintf('$%.4ge^{-t/%.4g}$', v_div, tau_b));
end
