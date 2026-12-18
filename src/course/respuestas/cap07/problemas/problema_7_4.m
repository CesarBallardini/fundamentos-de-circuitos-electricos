function problema_7_4()
  % Problema 7.4 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de un capacitor al cambiar la llave.
  v0 = 40;              % capacitor abierto, sin caída en 5 kΩ
  tau = 2e3 * 10e-6;
  printf('τ = %.6g s\n', tau);
  printf('v(0+) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', 0);
  printf('v(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', v0, 1 / tau));
end
