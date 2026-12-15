function problema_6_51()
  % Problema 6.51 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente de la figura 6.73.
  % Figura 6.73: 10 mH || (25 mH + 60 || 20 || 30 mH).
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  Leq = paralelo([10, 25 + paralelo([60 20 30])]);   % mH
  printf('Leq = %.6g mH\n', Leq);
end
