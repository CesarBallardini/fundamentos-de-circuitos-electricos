function problema_7_39()
  % Problema 7.39 (Alexander y Sadiku, 3.ª ed., sección 7.5): tensión del capacitor antes y después de la llave.
  va0 = 20 * 1 / (4 + 1); va_inf = 20; tau_a = 4 * 2;
  vb0 = 12 - 2 * 4; vb_inf = 12; tau_b = 3 * 2;
  fmt = '$%.4g - %.4ge^{-t/%.4g}$';
  printf('a) v, t < 0 = %.6g V\n', va0);
  printf('a) τ = %.6g s\n', tau_a);
  printf('a) v(t), t > 0 = %s V\n', sprintf(fmt, va_inf, va_inf - va0, tau_a));
  printf('b) v, t < 0 = %.6g V\n', vb0);
  printf('b) τ = %.6g s\n', tau_b);
  printf('b) v(t), t > 0 = %s V\n', sprintf(fmt, vb_inf, vb_inf - vb0, tau_b));
end
