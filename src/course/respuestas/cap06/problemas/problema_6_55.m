function problema_6_55()
  % Problema 6.55 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos redes de inductores iguales.
  % Figura 6.77 con L = 1: a) L + (2L || L/2); b) L || (L/2 + L/2).
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  lado = paralelo([1 + 1, paralelo([1 1])]);
  La = 1 + lado;
  Lb = paralelo([1, paralelo([1 1]) + paralelo([1 1])]);
  printf('a) Leq/L = %.6g\n', La);
  printf('b) Leq/L = %.6g\n', Lb);
end
