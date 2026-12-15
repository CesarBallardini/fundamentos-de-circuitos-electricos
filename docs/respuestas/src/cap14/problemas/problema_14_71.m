function problema_14_71()
  % Problema 14.71 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar el circuito tanque a L = 1 H y C = 1 F.
  % (Km/Kf)·0.04 = 1 y 1e-6/(KmKf) = 1; R' = KmR, L' = (Km/Kf)L, C' = C/(KmKf); ω0' = Kf ω0.
  R = 50;
  L = 0.04;
  C = 1e-6;
  Km = sqrt(C / L);   % Km/Kf = 1/L y KmKf = C, con L' = 1 H y C' = 1 F
  Kf = Km * L;
  printf('Km = %.6g\n', Km);
  printf('Kf = %.6g\n', Kf);
  printf('R'' = %.6g Ω\n', R * Km);
  printf('L'' = %.6g H\n', L * Km / Kf);
  printf('C'' = %.6g F\n', C / (Km * Kf));
  printf('ω0'' = %.6g rad/s\n', sqrt(1 / (L * C) - (R / L)^2) * Kf);
end
