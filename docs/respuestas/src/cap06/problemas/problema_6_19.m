function problema_6_19()
  % Problema 6.19 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de una red de cinco nodos.
  % Figura 6.53: reducción serie-paralelo desde el lado derecho.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  qb = 50 + serie([30 + 20 + 10, 60]);   % µF entre Q y b
  pb = 12 + serie([80 + 40, qb]);        % µF entre P y b
  Ceq = serie([12 pb]);
  printf('Ceq = %.6g µF\n', Ceq);
end
