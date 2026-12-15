function problema_7_38()
  % Problema 7.38 (Alexander y Sadiku, 3.ª ed., sección 7.4): respuesta de escalón a partir de la ecuación.
  tau = 1 / 3;
  i_inf = 2 / 3;
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', 0);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('i(t) = %s A\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', i_inf, i_inf, 1 / tau));
end
