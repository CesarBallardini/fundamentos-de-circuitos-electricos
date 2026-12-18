function problema_2_46()
  % Problema 2.46 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): corriente de una fuente de 48 V.
  % Reducción a una sola resistencia en serie (24 Ω); I = 48/Req (figura 2.110).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Req = 4 + par([20 5]) + par([15 15 15]) + 5 + par([24 8]);
  printf('I = %.6g A\n', 48 / Req);
end
