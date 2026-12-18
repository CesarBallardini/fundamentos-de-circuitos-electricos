function problema_7_44()
  % Problema 7.44 (Alexander y Sadiku, 3.ª ed., sección 7.5): corriente del capacitor al cambiar de fuente.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 2;
  v0 = 30 * 3 / (6 + 3);
  v_inf = 12 * 3 / (6 + 3);
  tau = par([6, 3]) * C;
  i0 = C * (v_inf - v0) / tau;
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', 0);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-t/%.4g}$', i0, tau));
  printf('v(t) = %s V\n', sprintf('$%.4g + %.4ge^{-t/%.4g}$', v_inf, v0 - v_inf, tau));
end
