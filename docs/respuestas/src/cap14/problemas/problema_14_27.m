function problema_14_27()
  % Problema 14.27 (Alexander y Sadiku, 3.ª ed., sección 14.5): diseño de un RLC en serie con ω0 = 40 y B = 10 rad/s.
  % R = 10 Ω elegida; L = R/B y C = 1/(ω0²L) con ω0 = 40 y B = 10 rad/s; Q = ω0/B.
  omega0 = 40;
  B = 10;
  R = 10;   % elegida
  L = R / B;
  printf('R = %.6g Ω\n', R);
  printf('L = %.6g H\n', L);
  printf('C = %.6g F\n', 1 / (omega0^2 * L));
  printf('Q = %.6g\n', omega0 / B);
end
