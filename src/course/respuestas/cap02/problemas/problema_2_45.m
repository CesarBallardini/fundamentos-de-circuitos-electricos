function problema_2_45()
  % Problema 2.45 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): R_ab de dos redes.
  % Reducción serie-paralelo, identificando el nodo C del conductor derecho (figura 2.109).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  r_AB = par([25, par([20 + par([12 60]), 30]) + 10]);
  printf('a) Rab = %.6g Ω\n', par([10, 40, par([20 30])]) + 5 + 50);
  printf('b) Rab = %.6g Ω\n', 5 + r_AB + 15);
end
