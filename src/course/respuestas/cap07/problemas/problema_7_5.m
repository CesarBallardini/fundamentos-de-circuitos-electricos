function problema_7_5()
  % Problema 7.5 (Alexander y Sadiku, 3.ª ed., sección 7.2): corriente de un resistor durante la descarga.
  C = 1 / 3;
  vC0 = 24 * 4 / (2 + 4);
  tau = (5 + 4) * C;
  i0 = vC0 / (5 + 4);
  printf('vC(0) = %.6g V\n', vC0);
  printf('τ = %.6g s\n', tau);
  printf('i(0+) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', 0);
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-t/%.4g}$', i0, tau));
end
