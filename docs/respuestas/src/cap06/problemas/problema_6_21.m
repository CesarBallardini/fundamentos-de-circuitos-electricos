function problema_6_21()
  % Problema 6.21 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de una escalera.
  % Figura 6.55: escalera reducida desde el extremo.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  Ceq = serie([5, 2 + serie([6, 3 + serie([4 12])])]);   % µF
  printf('Ceq = %.6g µF\n', Ceq);
end
