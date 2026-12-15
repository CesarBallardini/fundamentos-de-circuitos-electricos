function problema_13_31()
  % Problema 13.31 (Alexander y Sadiku, 3.ª ed., sección 13.4): redes T y Π equivalentes.
  % T: L1 - M, L2 - M, M. Pi: (L1 L2 - M^2) dividido por L2 - M, L1 - M y M.
  L1 = 15; L2 = 20; M = 5;
  d = L1 * L2 - M^2;
  printf('T: La, Lb, Lc = %s H\n', lista([L1 - M, L2 - M, M]));
  printf('Π: LA, LB, LC = %s H\n', lista([d / (L2 - M), d / (L1 - M), d / M]));
end

function s = lista(x)
  % Valores reales separados por comas.
  s = strjoin(arrayfun(@(y) sprintf('%.6g', y), x, 'UniformOutput', false), ', ');
end
