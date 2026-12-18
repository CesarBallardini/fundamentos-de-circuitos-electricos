function problema_6_56()
  % Problema 6.56 (Alexander y Sadiku, 3.ª ed., sección 6.5): red de inductores iguales con arcos.
  % Figura 6.78 con L = 1: L || (L/3 + L + L/3).
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  camino = paralelo([1 1 1]) + 1 + paralelo([1 1 1]);
  Leq = paralelo([1 camino]);
  printf('Leq/L = %.6g\n', Leq);
end
