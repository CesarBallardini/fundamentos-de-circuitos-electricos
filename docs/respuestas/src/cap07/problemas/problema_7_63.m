function problema_7_63()
  % Problema 7.63 (Alexander y Sadiku, 3.ª ed., sección 7.6): descarga de un inductor cuando la fuente se anula.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  i0 = 10 / 5;
  tau = 0.5 / par([5, 20]);
  v0 = -0.5 * i0 / tau;   % L di/dt en 0+
  k = 1 / tau;
  printf('i, t < 0 = %.6g A\n', i0);
  printf('v, t < 0 = %.6g V\n', 0);
  printf('i(t), t > 0 = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, k));
  printf('v(t), t > 0 = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, k));
  printf('τ = %.6g s\n', tau);
end
