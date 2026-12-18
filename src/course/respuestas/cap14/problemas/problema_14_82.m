function problema_14_82()
  % Problema 14.82 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar un pasabajas activo.
  % Km de C' = C/(KmKf) con C = 1 F, C' = 1 µF y Kf = 200; R' = KmR.
  Kf = 200;
  C = 1;
  C2 = 1e-6;
  Km = C / (C2 * Kf);   % C' = C/(KmKf)
  printf('Km = %.6g\n', Km);
  printf('Ri'' = %.6g Ω\n', 1 * Km);
  printf('Rf'' = %.6g Ω\n', 2 * Km);
  printf('Cf'' = %.6g F\n', C2);
end
