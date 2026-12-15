function problema_2_38()
  % Problema 2.38 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): resistencia vista por la fuente.
  % Reducción serie-paralelo; io = 40/Req (figura 2.102).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Req = 5 + par([15, 60, par([6 12]) + par([20 80])]);
  printf('Req = %.6g Ω\n', Req);
  printf('io = %.6g A\n', 40 / Req);
end
