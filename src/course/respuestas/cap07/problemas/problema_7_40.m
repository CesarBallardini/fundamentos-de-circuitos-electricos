function problema_7_40()
  % Problema 7.40 (Alexander y Sadiku, 3.ª ed., sección 7.5): otros dos circuitos RC con una llave.
  va0 = 12; va_inf = 4; tau_a = 2 * 3;
  vb = 6 * 2;
  printf('a) v, t < 0 = %.6g V\n', va0);
  printf('a) τ = %.6g s\n', tau_a);
  printf('a) v(t), t > 0 = %s V\n', sprintf('$%.4g + %.4ge^{-t/%.4g}$', va_inf, va0 - va_inf, tau_a));
  printf('b) v, t < 0 = %.6g V\n', vb);
  printf('b) v(t), t > 0 = %s V\n', sprintf('$%.4g$', vb));
end
