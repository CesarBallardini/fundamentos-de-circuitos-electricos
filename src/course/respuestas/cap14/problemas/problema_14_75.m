function problema_14_75()
  % Problema 14.75 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento con Km = 10 y Kf = 10⁵.
  % R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf) con Km = 10 y Kf = 1e5.
  Km = 10;
  Kf = 1e5;
  printf('R'' = %.6g Ω\n', 20 * Km);
  printf('L'' = %.6g H\n', 4 * Km / Kf);
  printf('C'' = %.6g F\n', 1 / (Km * Kf));
end
