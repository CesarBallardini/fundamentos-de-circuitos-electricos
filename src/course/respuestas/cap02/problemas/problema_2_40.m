function problema_2_40()
  % Problema 2.40 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): escalera alimentada por 10 V.
  % Reducción desde el extremo; I = 10/Req (figura 2.104).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  R = 1 + 2;                  % el extremo
  R = 2 + par([6 R]);
  R = 3 + par([4 R]);
  printf('Req = %.6g Ω\n', R);
  printf('I = %.6g A\n', 10 / R);
end
