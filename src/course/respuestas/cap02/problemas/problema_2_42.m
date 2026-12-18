function problema_2_42()
  % Problema 2.42 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): R_ab de dos redes.
  % Reducción serie-paralelo (figura 2.106).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  printf('a) Rab = %.6g Ω\n', par([5, 8 + par([20 30])]));
  printf('b) Rab = %.6g Ω\n', 2 + par([4, 8, 5 + 3]) + par([5 10 4]));
end
