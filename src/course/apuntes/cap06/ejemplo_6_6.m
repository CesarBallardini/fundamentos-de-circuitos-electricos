function ejemplo_6_6()
  % Ejemplo 6.6 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 224): capacitancia equivalente de una red serie-paralelo.
  % Figura 6.16: 60 µF en serie con 20 µF || 6 µF || (5 µF serie 20 µF).
  % Respuesta del libro: Ceq = 20 µF.
  serie = @(c) 1 / sum(1 ./ c);           % capacitores en serie: serie([C1 C2 ...])
  abajo = 20 + 6 + serie([5 20]);         % µF, las tres ramas en paralelo
  Ceq = serie([60 abajo]);
  printf('Ceq = %.6g µF\n', Ceq);
end
