function problema_14_77()
  % Problema 14.77 (Alexander y Sadiku, 3.ª ed., sección 14.9): un RLC en serie escalado de tres maneras.
  % L = R/B, C = 1/(ω0²L); L' = (Km/Kf)L y C' = C/(KmKf) para tres pares (Km, Kf).
  L = 10 / 5;
  C = 1 / (40^2 * L);
  Km = [600 1 40];
  Kf = [1 1000 1e5];
  printf('L = %.6g H\n', L);
  printf('C = %.6g F\n', C);
  printf('a) L'' = %.6g H\n', L * Km(1) / Kf(1));
  printf('a) C'' = %.6g F\n', C / (Km(1) * Kf(1)));
  printf('b) L'' = %.6g H\n', L * Km(2) / Kf(2));
  printf('b) C'' = %.6g F\n', C / (Km(2) * Kf(2)));
  printf('c) L'' = %.6g H\n', L * Km(3) / Kf(3));
  printf('c) C'' = %.6g F\n', C / (Km(3) * Kf(3)));
end
