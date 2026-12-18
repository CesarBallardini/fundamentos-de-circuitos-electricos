function problema_14_39()
  % Problema 14.39 (Alexander y Sadiku, 3.ª ed., sección 14.6): resonancia de un circuito tanque.
  % Im Y = 0 con Y = jωC + 1/(R + jωL): ω0² = 1/(LC) − R²/L²; Z(ω0) = (R² + (ω0L)²)/R.
  R = 50;
  L = 40e-3;
  C = 1e-6;
  omega0 = sqrt(1 / (L * C) - (R / L)^2);
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('f0 = %.6g Hz\n', omega0 / (2 * pi));
  printf('Z(ω0) = %.6g Ω\n', (R^2 + (omega0 * L)^2) / R);
end
