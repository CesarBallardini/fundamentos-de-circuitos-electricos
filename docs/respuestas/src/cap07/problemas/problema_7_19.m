function problema_7_19()
  % Problema 7.19 (Alexander y Sadiku, 3.ª ed., sección 7.3): inductor con una fuente de corriente dependiente.
  i0 = 2;
  R_b = 40 * (1 - 0.5);   % vb/i, de la LCK en b
  tau = 6 / (10 + R_b);
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', 0);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, 1 / tau));
end
