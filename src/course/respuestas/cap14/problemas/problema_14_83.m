function problema_14_83()
  % Problema 14.83 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar un filtro Sallen-Key.
  % R' = KmR y C' = C/(KmKf) con Km = 100 y Kf = 1e5.
  Km = 100;
  Kf = 1e5;
  printf('R1'' = %.6g Ω\n', 10e3 * Km);
  printf('R2'' = %.6g Ω\n', 20e3 * Km);
  printf('C1'' = %.6g F\n', 1e-6 / (Km * Kf));
  printf('C2'' = %.6g F\n', 5e-6 / (Km * Kf));
end
