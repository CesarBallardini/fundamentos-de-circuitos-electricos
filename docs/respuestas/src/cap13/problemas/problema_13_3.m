function problema_13_3()
  % Problema 13.3 (Alexander y Sadiku, 3.ª ed., sección 13.2): inductancias a partir de las conexiones en serie.
  % L1 + L2 + 2M = 250 mH y L1 + L2 - 2M = 150 mH: 4M = 100 mH, L1 + L2 = 200 mH, L1 = 3 L2.
  aditiva = 0.25; opuesta = 0.15;   % H
  M = (aditiva - opuesta) / 4;
  L2 = (aditiva + opuesta) / 2 / 4;   % L1 + L2 = 4 L2
  L1 = 3 * L2;
  printf('L1 = %.6g H\n', L1);
  printf('L2 = %.6g H\n', L2);
  printf('M = %.6g H\n', M);
  printf('k = %.6g\n', M / sqrt(L1 * L2));
end
