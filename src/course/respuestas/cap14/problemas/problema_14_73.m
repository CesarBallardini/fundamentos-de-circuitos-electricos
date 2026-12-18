function problema_14_73()
  % Problema 14.73 (Alexander y Sadiku, 3.ª ed., sección 14.9): valores originales de un circuito escalado.
  % Se invierten R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf) con Km = 800 y Kf = 1000.
  Km = 800;
  Kf = 1000;
  printf('R = %.6g Ω\n', 12e3 / Km);
  printf('L = %.6g H\n', 40e-6 * Kf / Km);
  printf('C = %.6g F\n', 300e-9 * Km * Kf);
end
