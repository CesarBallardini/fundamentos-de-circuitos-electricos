function problema_14_81()
  % Problema 14.81 (Alexander y Sadiku, 3.ª ed., sección 14.9): red RLCG con una impedancia dada.
  % 1/C = 1000, R/L = 1, G/C = 1 y (1 + GR)/(LC) = 2501; b) Kf = 1000.
  C = 1 / 1000;
  G = 1 * C;                % G/C = 1
  L = 1 / (2501 * C - G);   % (1 + GR)/(LC) = 2501 con R = L
  R = 1 * L;                % R/L = 1
  Kf = 1000;
  printf('a) R = %.6g Ω\n', R);
  printf('a) L = %.6g H\n', L);
  printf('a) C = %.6g F\n', C);
  printf('a) G = %.6g S\n', G);
  printf('b) L'' = %.6g H\n', L / Kf);
  printf('b) C'' = %.6g F\n', C / Kf);
end
