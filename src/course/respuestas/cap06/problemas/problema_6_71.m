function problema_6_71()
  % Problema 6.71 (Alexander y Sadiku, 3.ª ed., sección 6.6): diseño de un integrador sumador.
  % Integrador sumador con C = 2 µF: R_k = 1/(C peso_k), con pesos 1, 4 y 10.
  C = 2e-6;                          % F
  R = 1 ./ (C * [1 4 10]) / 1e3;     % kOhm
  printf('R1 = %.6g kΩ\n', R(1));
  printf('R2 = %.6g kΩ\n', R(2));
  printf('R3 = %.6g kΩ\n', R(3));
end
