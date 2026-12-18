function problema_6_49()
  % Problema 6.49 (Alexander y Sadiku, 3.ª ed., sección 6.5): red de inductores de 10 mH.
  % Figura 6.72 (10 mH cada uno): (5 + 10) mH en paralelo con 10 y 10 mH.
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  lado = paralelo([10 10]) + 10;      % mH
  Leq = paralelo([lado 10 10]);
  printf('Leq = %.6g mH\n', Leq);
end
