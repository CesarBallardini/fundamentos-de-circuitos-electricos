function problema_7_48()
  % Problema 7.48 (Alexander y Sadiku, 3.ª ed., sección 7.5): descarga de un capacitor cuando se apaga la fuente.
  v0 = 1 * 10;
  tau = (10 + 20) * 0.1;
  i0 = -v0 / (10 + 20);
  printf('v, t < 0 = %.6g V\n', v0);
  printf('i, t < 0 = %.6g A\n', 0);
  printf('v(t), t > 0 = %s V\n', sprintf('$%.4ge^{-t/%.4g}$', v0, tau));
  printf('i(t), t > 0 = %s A\n', sprintf('$%.4ge^{-t/%.4g}$', i0, tau));
  printf('τ = %.6g s\n', tau);
end
