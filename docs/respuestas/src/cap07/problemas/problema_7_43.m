function problema_7_43()
  % Problema 7.43 (Alexander y Sadiku, 3.ª ed., sección 7.5): capacitor con una fuente de corriente dependiente.
  v0 = (80 / 40) / (1 / 40 + 1 / 80 - 0.5 / 80);   % LCK en a antes de abrir
  i0 = v0 / 80;
  tau = (80 / (1 - 0.5)) * 3;
  printf('i, t < 0 = %.6g A\n', i0);
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', 0);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-t/%.4g}$', i0, tau));
end
