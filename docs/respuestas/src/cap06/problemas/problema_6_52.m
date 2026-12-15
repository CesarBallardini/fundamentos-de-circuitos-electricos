function problema_6_52()
  % Problema 6.52 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente de la figura 6.74.
  % Figura 6.74: 5 H || ([10 H || (4 + 6 H)] + 3 H + 7 H).
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  Leq = paralelo([5, paralelo([10, 4 + 6]) + 3 + 7]);   % H
  printf('Leq = %.6g H\n', Leq);
end
