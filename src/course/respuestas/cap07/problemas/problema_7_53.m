function problema_7_53()
  % Problema 7.53 (Alexander y Sadiku, 3.ª ed., sección 7.6): corriente del inductor antes y después de la llave.
  ia0 = 25 / (3 + 2); tau_a = 4 / 2;
  ib0 = 6; tau_b = 3 / 2;
  printf('a) i, t < 0 = %.6g A\n', ia0);
  printf('a) i(t), t > 0 = %s A\n', sprintf('$%.4ge^{-t/%.4g}$', ia0, tau_a));
  printf('b) i, t < 0 = %.6g A\n', ib0);
  printf('b) i(t), t > 0 = %s A\n', sprintf('$%.4ge^{-%.4gt}$', ib0, 1 / tau_b));
end
