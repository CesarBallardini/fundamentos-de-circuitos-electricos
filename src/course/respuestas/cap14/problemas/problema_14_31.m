function problema_14_31()
  % Problema 14.31 (Alexander y Sadiku, 3.ª ed., sección 14.6): diseño de un RLC en paralelo con ω0 = 10 rad/s y Q = 20.
  % C = Q/(ω0R), L = 1/(ω0²C) y B = ω0/Q con ω0 = 10 rad/s, Q = 20 y R = 10 Ω.
  omega0 = 10;
  Q = 20;
  R = 10;
  C = Q / (omega0 * R);
  printf('C = %.6g F\n', C);
  printf('L = %.6g H\n', 1 / (omega0^2 * C));
  printf('B = %.6g rad/s\n', omega0 / Q);
end
