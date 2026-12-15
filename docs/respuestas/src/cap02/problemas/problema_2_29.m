function problema_2_29()
  % Problema 2.29 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): escalera de resistores de 1 Ω.
  % Reducción desde el extremo de la escalera (figura 2.93).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  R = 1 + 1;   % el extremo: serie y paralelo finales
  for k = 1:2
    R = 1 + par([1 R]);
  end
  printf('Req = %.6g Ω\n', R);
end
