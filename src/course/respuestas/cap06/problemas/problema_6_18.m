function problema_6_18()
  % Problema 6.18 (Alexander y Sadiku, 3.ª ed., sección 6.3): red de capacitores iguales.
  % Figura 6.52 (4 µF cada uno): 6 µF, 8 µF y 6 µF en serie.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  c = 4;                      % µF
  lado = c + serie([c c]);
  Ceq = serie([lado, c + c, lado]);
  printf('Ceq = %.6g µF\n', Ceq);
end
