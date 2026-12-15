function problema_6_17()
  % Problema 6.17 (Alexander y Sadiku, 3.ª ed., sección 6.3): capacitancia equivalente de tres redes.
  % Figura 6.51: reducción serie-paralelo de las tres redes.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  Ca = serie([4, 3 + 6 + serie([12 4])]);
  Cb = 5 + serie([6, 4 + 2]);
  Cc = serie([2, serie([3 6]) + 4, 3]);
  printf('a) Ceq = %.6g F\n', Ca);
  printf('b) Ceq = %.6g F\n', Cb);
  printf('c) Ceq = %.6g F\n', Cc);
end
