function problema_6_14()
  % Problema 6.14 (Alexander y Sadiku, 3.ª ed., sección 6.3): dos ramas serie en paralelo.
  % (20 pF serie 60 pF) || (30 pF serie 70 pF).
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  Ceq = serie([20 60]) + serie([30 70]);   % pF
  printf('Ceq = %.6g pF\n', Ceq);
end
