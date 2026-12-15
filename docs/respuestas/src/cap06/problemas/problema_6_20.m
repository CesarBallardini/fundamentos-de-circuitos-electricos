function problema_6_20()
  % Problema 6.20 (Alexander y Sadiku, 3.ª ed., sección 6.3): tres grupos en paralelo, en serie.
  % Figura 6.54: 2 µF, 6 µF y 12 µF en serie.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  Ceq = serie([2 * 1, 3 * 2, 4 * 3]);   % µF
  printf('Ceq = %.6g µF\n', Ceq);
end
