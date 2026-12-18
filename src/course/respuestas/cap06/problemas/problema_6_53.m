function problema_6_53()
  % Problema 6.53 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente de la figura 6.75.
  % Figura 6.75: reducción serie-paralelo de los triángulos interiores.
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  n1n3 = paralelo([5, 8 + 12]);       % mH
  n3n4 = paralelo([6, 4 + 8]);
  Leq = 6 + paralelo([8, n1n3 + n3n4]) + 10;
  printf('Leq = %.6g mH\n', Leq);
end
