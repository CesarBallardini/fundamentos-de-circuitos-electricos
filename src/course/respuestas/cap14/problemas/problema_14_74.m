function problema_14_74()
  % Problema 14.74 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento con Km = 100 y Kf = 10⁶.
  % R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf) con Km = 100 y Kf = 1e6.
  Km = 100;
  Kf = 1e6;
  printf('R1'' = %.6g Ω\n', 3 * Km);
  printf('R2'' = %.6g Ω\n', 10 * Km);
  printf('L'' = %.6g H\n', 2 * Km / Kf);
  printf('C'' = %.6g F\n', 0.1 / (Km * Kf));
end
