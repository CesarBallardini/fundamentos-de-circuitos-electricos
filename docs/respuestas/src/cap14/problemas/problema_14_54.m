function problema_14_54()
  % Problema 14.54 (Alexander y Sadiku, 3.ª ed., sección 14.7): diseño de un rechazabanda con ω0 = 10 rad/s y Q = 20.
  % R = 10 Ω elegida; B = ω0/Q = R/L y C = 1/(ω0²L), con ω0 = 10 rad/s y Q = 20.
  omega0 = 10;
  Q = 20;
  R = 10;   % elegida
  L = R / (omega0 / Q);
  printf('R = %.6g Ω\n', R);
  printf('L = %.6g H\n', L);
  printf('C = %.6g F\n', 1 / (omega0^2 * L));
end
