function problema_7_9()
  % Problema 7.9 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de 3 mF en 4 kΩ.
  vo0 = 6 * 4e3 / (2e3 + 4e3);
  tau = 4e3 * 3e-3;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-t/%.4g}$', vo0, tau));
end
