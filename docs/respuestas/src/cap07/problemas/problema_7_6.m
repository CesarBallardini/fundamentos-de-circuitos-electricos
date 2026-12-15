function problema_7_6()
  % Problema 7.6 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de un capacitor en 2 kΩ.
  v0 = 24 * 2e3 / (10e3 + 2e3);
  tau = 2e3 * 40e-6;
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', 0);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, 1 / tau));
end
