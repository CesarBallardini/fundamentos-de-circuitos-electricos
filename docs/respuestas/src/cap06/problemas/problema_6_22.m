function problema_6_22()
  % Problema 6.22 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de una red con cables oblicuos.
  % Figura 6.56: 40 µF en paralelo con (60, 20 y 30 µF en serie).
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  camino = serie([10 + 35 + 15, 20, 10 + 5 + 15]);   % µF
  Ceq = 40 + camino;
  printf('Ceq = %.6g µF\n', Ceq);
end
