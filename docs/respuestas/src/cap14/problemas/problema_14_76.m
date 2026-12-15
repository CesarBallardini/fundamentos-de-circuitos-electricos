function problema_14_76()
  % Problema 14.76 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento de un RLC en paralelo.
  % R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf) con Km = 500 y Kf = 1e5.
  Km = 500;
  Kf = 1e5;
  printf('R'' = %.6g Ω\n', 5e3 * Km);
  printf('L'' = %.6g H\n', 10e-3 * Km / Kf);
  printf('C'' = %.6g F\n', 20e-6 / (Km * Kf));
end
