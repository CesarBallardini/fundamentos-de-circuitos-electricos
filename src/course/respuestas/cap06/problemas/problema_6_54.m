function problema_6_54()
  % Problema 6.54 (Alexander y Sadiku, 3.ª ed., sección 6.5): un inductor en cortocircuito.
  % Figura 6.76: el de 10 H está en corto; 4 H + 6 || 12 || (9 + 3) H.
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  Leq = 4 + paralelo([6, 12, 9 + 3]);   % H
  printf('Leq = %.6g H\n', Leq);
end
