function problema_14_28()
  % Problema 14.28 (Alexander y Sadiku, 3.ª ed., sección 14.5): RLC en serie con B = 20 rad/s y ω0 = 1000 rad/s.
  % L = R/B, C = 1/(ω0²L) y Q = ω0/B, con R = 10 Ω, B = 20 rad/s y ω0 = 1000 rad/s.
  R = 10;
  B = 20;
  omega0 = 1000;
  L = R / B;
  printf('L = %.6g H\n', L);
  printf('C = %.6g F\n', 1 / (omega0^2 * L));
  printf('Q = %.6g\n', omega0 / B);
end
