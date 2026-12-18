function problema_6_60()
  % Problema 6.60 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos inductores en paralelo con una fuente de tensión.
  % Figura 6.82: vo = 4 exp(-2t) V; io = 2 + (1/5) int_0^t vo = 2.4 - 0.4 exp(-2t) A.
  L = 5;          % H
  a = 4 / 2 / L;  % A
  printf('vo(t) = %s V\n', sprintf('$%ge^{-2t}$', 4));
  printf('io(t) = %s A\n', sprintf('$%g-%ge^{-2t}$', 2 + a, a));
end
