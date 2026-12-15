function problema_7_72()
  % Problema 7.72 (Alexander y Sadiku, 3.ª ed., sección 7.7): seguidor que carga un capacitor con valor inicial.
  R = 10e3; C = 10e-6; v0 = -2; v_inf = 3;
  tau = R * C;
  io0 = (3 - v0) / R;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('io(0+) = %.6g mA\n', io0 * 1e3);
  printf('io(∞) = %.6g mA\n', 0);
  printf('io(t) = %s mA\n', sprintf('$%.4ge^{-%.4gt}$', io0 * 1e3, k));
  printf('v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', v_inf, v_inf - v0, k));
end
