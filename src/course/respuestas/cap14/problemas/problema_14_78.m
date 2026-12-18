function problema_14_78()
  % Problema 14.78 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar la red del problema 14.46.
  % R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf) con R = 1 Ω, L = 1 H, C = 1 F, Km = 1000 y Kf = 1e4.
  Km = 1000;
  Kf = 1e4;
  printf('R'' = %.6g Ω\n', 1 * Km);
  printf('L'' = %.6g H\n', 1 * Km / Kf);
  printf('C'' = %.6g F\n', 1 / (Km * Kf));
end
