function problema_2_43()
  % Problema 2.43 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): R_ab de dos redes.
  % Reducción serie-paralelo (figura 2.107).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  printf('a) Rab = %.6g Ω\n', par([5 20]) + par([10 40]));
  printf('b) Rab = %.6g Ω\n', par([80, 10 + par([60 20 30])]));
end
