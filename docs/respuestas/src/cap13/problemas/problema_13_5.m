function problema_13_5()
  % Problema 13.5 (Alexander y Sadiku, 3.ª ed., sección 13.2): máxima inductancia en serie y en paralelo.
  % M = k sqrt(L1 L2); serie aditiva L1 + L2 + 2M; paralelo aditivo (L1 L2 - M^2)/(L1 + L2 - 2M).
  L1 = 25e-3; L2 = 60e-3;   % H
  M = 0.5 * sqrt(L1 * L2);
  printf('M = %.6g H\n', M);
  printf('Leq serie = %.6g H\n', L1 + L2 + 2 * M);
  printf('Leq paralelo = %.6g H\n', (L1 * L2 - M^2) / (L1 + L2 - 2 * M));
end
