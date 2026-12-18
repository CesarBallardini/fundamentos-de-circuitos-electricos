function problema_7_12()
  % Problema 7.12 (Alexander y Sadiku, 3.ª ed., sección 7.3): descarga de un inductor en 4 Ω.
  i0 = 12 / 3;
  tau = 2 / 4;
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', 0);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, 1 / tau));
end
