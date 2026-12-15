function problema_6_50()
  % Problema 6.50 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos ramas serie de inductores en paralelo.
  % (16 + 14) mH || (24 + 36) mH.
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  Leq = paralelo([16 + 14, 24 + 36]);   % mH
  printf('Leq = %.6g mH\n', Leq);
end
