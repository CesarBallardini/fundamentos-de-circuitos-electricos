function problema_7_41()
  % Problema 7.41 (Alexander y Sadiku, 3.ª ed., sección 7.5): carga de un capacitor al cerrar la llave.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  v_inf = 12 * 30 / (6 + 30);
  tau = par([6, 30]) * 1;
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', 0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-t/%.4g}$', v_inf, v_inf, tau));
end
